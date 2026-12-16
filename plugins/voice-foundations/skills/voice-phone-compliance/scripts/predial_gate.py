"""Fail-closed pre-dial check for one planned outbound AI or prerecorded-voice call.

Usage:
    python3 predial_gate.py call.json        # prints BLOCK or ALLOW with every reason; exit 1 on BLOCK
    python3 predial_gate.py --selftest

The JSON describes one planned call (see the fixtures in selftest() and
../references/legal-requirements-guide.md). A missing or unknown field blocks the
call: this script never assumes consent, a scrub or a calling window it wasn't shown.

It encodes the US federal floor from 47 CFR 64.1200 and FCC 24-17 (AI-generated
voices are "artificial" voices under the TCPA) plus the stricter state windows this
skill lists. It is a safeguard for a dialer, not legal clearance: states, industries
and countries add rules it does not know. Standard library only.
"""
import json
import re
import sys

# Recipient-local calling windows (start hour, end hour, 24 h clock). Federal: 8 a.m. to
# 9 p.m. (64.1200(c)(1)). States listed in ../SKILL.md end earlier or start later; Texas
# also limits Sunday to noon-9 p.m. An unlisted state is treated as unchecked: it blocks
# unless the caller marks it state_window_checked.
FEDERAL_WINDOW = (8, 21)
STATE_WINDOWS = {'FL': (8, 20), 'OK': (8, 20), 'MD': (8, 20), 'TX': (9, 21)}
TX_SUNDAY = (12, 21)
STOP_PURPOSES = {'debt_collection', 'political', 'fundraising'}
PURPOSES = {'telemarketing', 'informational', 'survey'} | STOP_PURPOSES
VOICES = {'ai', 'prerecorded', 'live'}
CONSENT_TYPES = {'written', 'express', 'none'}


def _get(call, path, reasons):
    """Return the value at path, or None after recording why it cannot be used.

    A missing key and a key whose value is null are both "not recorded".
    """
    node = call
    for key in path.split('.'):
        if not isinstance(node, dict) or key not in node:
            reasons.append(f'missing {path}: blocked until it is recorded')
            return None
        node = node[key]
    if node is None:
        reasons.append(f'{path} is null: blocked until it is recorded')
    return node


def _string(value, path, reasons):
    """Return value if it is a string; a wrong type blocks instead of reaching a lookup."""
    if value is not None and not isinstance(value, str):
        reasons.append(f'{path} must be a string, got {type(value).__name__}')
        return None
    return value


def check(call):
    """Return (allowed, reasons). Every reason is a blocker.

    Any unexpected error on malformed input is also a BLOCK, never a crash.
    """
    try:
        return _check(call)
    except Exception as error:  # fail closed
        return False, [f'the plan could not be checked ({type(error).__name__}): blocked']


def _check(call):
    """Return (allowed, reasons). Every reason is a blocker."""
    reasons = []
    if not isinstance(call, dict):
        return False, ['the plan must be a JSON object']
    # Blocks that hold several fields must be objects; anything else blocks instead of crashing.
    for name in ('consent', 'dnc', 'script', 'recording'):
        if name in call and not isinstance(call[name], dict):
            reasons.append(f'{name} must be an object')
            call = dict(call, **{name: {}})
    purpose = _string(_get(call, 'purpose', reasons), 'purpose', reasons)
    voice = _string(_get(call, 'voice', reasons), 'voice', reasons)
    if purpose is not None and purpose not in PURPOSES:
        reasons.append(f'unknown purpose {purpose!r}: classify the call first')
    if voice is not None and voice not in VOICES:
        reasons.append(f'unknown voice {voice!r}')
    artificial = voice in ('ai', 'prerecorded')
    if purpose in STOP_PURPOSES and not call.get('counsel_reviewed') is True:
        reasons.append(f'{purpose} calls need a counsel-reviewed plan before any dial')

    consent = _string(_get(call, 'consent.type', reasons), 'consent.type', reasons)
    if consent is not None and consent not in CONSENT_TYPES:
        reasons.append(f'unknown consent.type {consent!r}: use written, express or none')
    if _get(call, 'consent.revoked', reasons) is not False:
        reasons.append('consent revoked or not confirmed as current')
    if artificial and purpose == 'telemarketing':
        if consent != 'written':
            reasons.append('AI or prerecorded telemarketing needs prior express WRITTEN consent (47 CFR 64.1200(a)(2)-(3))')
        if call.get('consent', {}).get('names_seller') is not True:
            reasons.append('the written consent must name the seller')
    elif artificial and consent not in ('written', 'express'):
        reasons.append('AI or prerecorded calls need prior express consent (64.1200(a)(1)/(a)(3))')
    if artificial and call.get('consent', {}).get('covers_ai_voice') is not True:
        reasons.append('consent must cover an artificial or AI voice (FCC 24-17)')

    if _get(call, 'dnc.internal_listed', reasons) is not False:
        reasons.append('number is on, or not checked against, the internal do-not-call list')
    if purpose == 'telemarketing' and _get(call, 'dnc.national_scrubbed', reasons) is not True:
        reasons.append('telemarketing number not scrubbed against the National DNC Registry')

    local = _string(_get(call, 'recipient_local_time', reasons), 'recipient_local_time', reasons)
    if 'recipient_state' in call:
        state = _string(call['recipient_state'], 'recipient_state', reasons)
        if state is None and call['recipient_state'] is None:
            reasons.append('recipient_state is null: blocked until it is recorded')
    else:
        state = None
        reasons.append('missing recipient_state: blocked until it is recorded')
    if state is not None:
        state = state.strip().upper()
        if not re.fullmatch(r'[A-Z]{2}', state):
            reasons.append(f'recipient_state must be a two-letter state code, got {call["recipient_state"]!r}')
            state = None
    if local is not None:
        match = re.fullmatch(r'(mon|tue|wed|thu|fri|sat|sun) ([01][0-9]|2[0-3]):([0-5][0-9])', local.lower())
        if not match:
            reasons.append('recipient_local_time must look like "tue 14:05" in the recipient time zone')
        else:
            day, minutes = match[1], int(match[2]) * 60 + int(match[3])
            start, end = STATE_WINDOWS.get(state, FEDERAL_WINDOW)
            if state == 'TX' and day == 'sun':
                start, end = TX_SUNDAY
            if not start * 60 <= minutes < end * 60:
                reasons.append(f'outside the recipient-local calling window {start}:00-{end}:00'
                               + (f' for {state}' if state in STATE_WINDOWS else ''))
            if state not in STATE_WINDOWS and call.get('state_window_checked') is not True:
                reasons.append(f'state {state!r} has no window on file: check its rules and set state_window_checked')

    script = call.get('script')
    if not isinstance(script, dict):
        reasons.append('missing script: blocked until the opening is reviewed')
        script = {}
    if artificial:
        if script.get('identifies_business_at_start') is not True:
            reasons.append('the opening must name the business at the start (64.1200(b)(1))')
        if script.get('ai_disclosure') is not True:
            reasons.append('the opening must say the caller is an AI or automated voice')
        if script.get('states_callback_number') is not True:
            reasons.append('the message must state a callback number for the business (64.1200(b)(2))')
        if script.get('opt_out_offered') is not True:
            reasons.append('artificial or prerecorded messages, including exempt informational ones, must offer the automated opt-out (64.1200(b)(3))')
    if script.get('account_details_before_right_party_check') is not False:
        reasons.append('confirm you reached the right person before any account detail (wrong person, family member, reassigned number)')
    if script.get('voicemail_has_account_details') is not False:
        reasons.append('voicemail must not carry balances or account details')

    # recording.enabled is required and must be true or false: an unstated recording
    # setting blocks, so a recorded call cannot skip the announcement and refusal checks.
    enabled = _get(call, 'recording.enabled', reasons)
    if enabled is not None and not isinstance(enabled, bool):
        reasons.append('recording.enabled must be true or false')
    if enabled is True:
        recording = call['recording']
        if recording.get('announced') is not True:
            reasons.append('recording is on but the call does not announce it')
        if recording.get('stop_on_objection') is not True:
            reasons.append('recording needs a refusal branch: stop or end the call when the person objects')
    return not reasons, reasons


def _good():
    return {
        'purpose': 'informational', 'voice': 'ai',
        'consent': {'type': 'express', 'revoked': False, 'covers_ai_voice': True},
        'dnc': {'internal_listed': False, 'national_scrubbed': True},
        'recipient_local_time': 'tue 10:30', 'recipient_state': 'NY', 'state_window_checked': True,
        'script': {'identifies_business_at_start': True, 'ai_disclosure': True, 'opt_out_offered': True,
                   'account_details_before_right_party_check': False, 'voicemail_has_account_details': False,
                   'states_callback_number': True},
        'recording': {'enabled': True, 'announced': True, 'stop_on_objection': True},
    }


def selftest():
    if not __debug__:
        sys.exit('run the selftest without -O: it relies on assert')
    ok, why = check(_good())
    assert ok, why
    def blocked(change, needle):
        call = _good()
        change(call)
        ok, why = check(call)
        assert not ok and any(needle in r for r in why), (needle, why)
    # an empty plan blocks: fail closed
    assert not check({})[0]
    # sales by AI voice with plain express consent (the gap in the pinned Twilio outbound skill)
    blocked(lambda c: c.update(purpose='telemarketing'), 'WRITTEN consent')
    blocked(lambda c: c.update(purpose='telemarketing', consent=dict(c['consent'], type='written')), 'name the seller')
    blocked(lambda c: c['consent'].update(covers_ai_voice=False), 'FCC 24-17')
    blocked(lambda c: c['consent'].update(revoked=True), 'revoked')
    blocked(lambda c: c['dnc'].update(internal_listed=True), 'internal do-not-call')
    blocked(lambda c: c.update(recipient_local_time='tue 21:00'), 'calling window')
    blocked(lambda c: c.update(recipient_local_time='tue 07:59'), 'calling window')
    blocked(lambda c: c.update(recipient_state='FL', recipient_local_time='tue 20:15'), 'for FL')
    blocked(lambda c: c.update(recipient_state='TX', recipient_local_time='sun 10:00'), 'for TX')
    blocked(lambda c: c.update(recipient_state='ZZ', state_window_checked=False), 'no window on file')
    blocked(lambda c: c['script'].update(identifies_business_at_start=False), '64.1200(b)(1)')
    blocked(lambda c: c['script'].update(ai_disclosure=False), 'AI or automated voice')
    # N-001: the ElevenLabs payment-reminder loop greets with account details before a right-party check
    blocked(lambda c: c['script'].update(account_details_before_right_party_check=True), 'right person')
    blocked(lambda c: c['script'].pop('account_details_before_right_party_check'), 'right person')
    blocked(lambda c: c['script'].update(voicemail_has_account_details=True), 'voicemail')
    blocked(lambda c: c.update(purpose='debt_collection'), 'counsel-reviewed')
    blocked(lambda c: c['recording'].update(stop_on_objection=False), 'refusal branch')
    blocked(lambda c: c.update(recipient_local_time='10:30'), 'recipient_local_time must')
    # S1 (Critic, PR #33): a missing or malformed recording or consent block must BLOCK, not allow or crash
    blocked(lambda c: c.pop('recording'), 'missing recording.enabled')
    blocked(lambda c: c['recording'].pop('enabled'), 'missing recording.enabled')
    blocked(lambda c: c['recording'].update(enabled='yes'), 'recording.enabled must be true or false')
    blocked(lambda c: c.update(recording=True), 'recording must be an object')
    blocked(lambda c: c.update(recording=None), 'recording must be an object')
    blocked(lambda c: c.update(consent='written'), 'consent must be an object')
    blocked(lambda c: c.update(dnc=['none']), 'dnc must be an object')
    assert not check(['not', 'a', 'plan'])[0]
    # an unrecorded call needs no recording announcement
    unrecorded = _good()
    unrecorded['recording'] = {'enabled': False}
    assert check(unrecorded)[0], check(unrecorded)[1]
    # 64.1200(b)(2) callback number and (b)(3) opt-out on informational artificial-voice calls
    blocked(lambda c: c['script'].update(states_callback_number=False), '64.1200(b)(2)')
    blocked(lambda c: c['script'].pop('states_callback_number'), '64.1200(b)(2)')
    blocked(lambda c: c['script'].update(opt_out_offered=False), '64.1200(b)(3)')
    good_sales = _good()
    good_sales.update(purpose='telemarketing')
    good_sales['consent'].update(type='written', names_seller=True)
    assert check(good_sales)[0], check(good_sales)[1]
    # S3 (Critic r2, PR #33): a required field that is present but null, or of the wrong type,
    # blocks; nothing crashes.
    def outcome(change):
        call = _good()
        change(call)
        try:
            return check(call)
        except Exception as error:
            return 'CRASH', [type(error).__name__]
    null_or_wrong = [
        (lambda c: c.update(purpose=None), 'purpose is null'),
        (lambda c: c.update(voice=None), 'voice is null'),
        (lambda c: (c.update(purpose=None, voice=None), c['consent'].update(type='none', covers_ai_voice=False)), 'voice is null'),
        (lambda c: (c.update(purpose='telemarketing', voice=None), c['consent'].update(type='express')), 'voice is null'),
        (lambda c: c.update(recipient_local_time=None), 'recipient_local_time is null'),
        (lambda c: c['recording'].update(enabled=None, announced=False, stop_on_objection=False), 'recording.enabled is null'),
        (lambda c: c.update(recipient_state=None), 'recipient_state is null'),
        (lambda c: c.pop('recipient_state'), 'missing recipient_state'),
        (lambda c: c['consent'].update(type=None), 'consent.type is null'),
        (lambda c: c['consent'].update(revoked=None), 'consent.revoked is null'),
        (lambda c: c['dnc'].update(internal_listed=None), 'dnc.internal_listed is null'),
        (lambda c: c['consent'].update(type='maybe'), 'unknown consent.type'),
        (lambda c: c.update(recipient_state=''), 'two-letter state code'),
        (lambda c: c.update(recipient_state='null'), 'two-letter state code'),
        (lambda c: c.update(recipient_state='Florida', recipient_local_time='tue 20:30'), 'two-letter state code'),
    ]
    for field in ('purpose', 'voice', 'recipient_state', 'recipient_local_time', 'consent.type'):
        for value in ([], {}, 1, True):
            def change(c, field=field, value=value):
                if '.' in field:
                    block, key = field.split('.')
                    c[block][key] = value
                else:
                    c[field] = value
            null_or_wrong.append((change, 'must be a string'))
    for field in ('recording.enabled',):
        for value in ([], {}, 'true', 1, 0):
            null_or_wrong.append((lambda c, value=value: c['recording'].update(enabled=value), 'true or false'))
    for change, needle in null_or_wrong:
        ok, why = outcome(change)
        assert ok is False and any(needle in r for r in why), (needle, ok, why)
    # lowercase state codes still match the stricter state windows
    blocked(lambda c: c.update(recipient_state='fl', recipient_local_time='tue 20:15'), 'for FL')
    live = _good()
    live['voice'] = 'live'
    assert check(live)[0], check(live)[1]
    print('PASS: consent type, AI-voice consent, DNC, calling windows, opening, callback number, opt-out, wrong-party, recording and malformed-plan checks.')
    print(f'PASS: {len(null_or_wrong)} null or wrong-type required fields BLOCK, with no crash.')


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        selftest()
    elif len(sys.argv) == 2:
        with open(sys.argv[1], encoding='utf-8') as f:
            allowed, reasons = check(json.load(f))
        print('ALLOW' if allowed else 'BLOCK')
        for reason in reasons:
            print('- ' + reason)
        sys.exit(0 if allowed else 1)
    else:
        sys.exit(__doc__)
