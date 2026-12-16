"""Offline booking starter: the "Tuesday at ten" call from the README, as text turns.

Usage:
    python3 examples/booking-starter/booking.py            # play the sample call
    python3 examples/booking-starter/booking.py --selftest # run the checks CI runs

No accounts, keys or network. It shows the three rules a real voice agent needs
before any speech or phone provider is involved:

1. Match what the caller said to a slot you actually offered; never invent one.
2. Read the slot back and write the booking only after a clear yes to that value.
3. If the caller interrupts the read-back, keep only what was heard and ask again.

Swap the text turns for your speech-to-text output and the print calls for your
text-to-speech, and these checks keep working. Standard library only.
"""
import re
import sys

OFFERED = {('tuesday', 10): 'Tuesday at 10 am', ('tuesday', 14): 'Tuesday at 2 pm',
           ('wednesday', 9): 'Wednesday at 9 am'}
HOURS = {'nine': 9, 'ten': 10, 'two': 2, 'eleven': 11}
YES = re.compile(r"\b(yes|yeah|yep|correct|right|that's right|sure)\b")
NO = re.compile(r"\b(no|not|nope|wrong|don't|change)\b")


def parse_slot(text):
    """Return an offered (day, hour) the caller named, or None. Unclear means ask again."""
    text = text.lower()
    day = next((d for d in ('monday', 'tuesday', 'wednesday', 'thursday', 'friday') if d in text), None)
    match = re.search(r'\b(\d{1,2}|nine|ten|eleven|two)\b(?:\s*(am|pm|a\.m\.|p\.m\.))?', text)
    if not day or not match:
        return None
    hour = int(match[1]) if match[1].isdigit() else HOURS[match[1]]
    if (match[2] or '').startswith('p') and hour < 12:
        hour += 12
    if hour < 8:  # "two" on a booking line means the afternoon
        hour += 12
    slot = (day, hour)
    return slot if slot in OFFERED else None


class Call:
    def __init__(self):
        self.state, self.slot, self.booked, self.said = 'ask', None, [], []

    def say(self, text):
        self.said.append(text)

    def hear(self, text, interrupted_after_words=None):
        """One caller turn. interrupted_after_words: how much of the agent's last line the
        caller heard before speaking over it (None means all of it)."""
        if interrupted_after_words is not None and self.said:
            heard = ' '.join(self.said[-1].split()[:interrupted_after_words])
            self.said[-1] = heard  # keep only what was heard in the history
            if self.state == 'confirm':
                self.state = 'ask'  # the read-back wasn't finished: the yes can't count
        if self.state == 'ask':
            slot = parse_slot(text)
            if slot is None:
                self.say('Sorry, which time works: ' + ', '.join(OFFERED.values()) + '?')
                return
            self.slot, self.state = slot, 'confirm'
            self.say(f'Just to check, that is {OFFERED[slot]}. Shall I book it?')
        elif self.state == 'confirm':
            text = text.lower()
            if NO.search(text) or not YES.search(text):
                self.slot, self.state = None, 'ask'
                self.say('No problem. Which time would you like instead?')
                return
            self.booked.append(self.slot)  # the only write, after a yes to this exact value
            self.state = 'done'
            self.say(f'You are booked for {OFFERED[self.slot]}.')


def selftest():
    if not __debug__:
        sys.exit('run the selftest without -O: it relies on assert')
    call = Call()
    call.hear('Tuesday at ten please')
    call.hear('yes')
    assert call.booked == [('tuesday', 10)], call.booked
    # a slot that was never offered is not booked and not invented
    call = Call()
    call.hear('Friday at ten')
    assert call.state == 'ask' and not call.booked
    # a negation after the read-back is not a yes
    call = Call()
    call.hear('Tuesday at two')
    call.hear("no, that's not right")
    assert not call.booked and call.state == 'ask'
    # an interrupted read-back: the yes doesn't count and the history keeps only what was heard
    call = Call()
    call.hear('Tuesday at ten')
    call.hear('yes', interrupted_after_words=3)
    assert not call.booked and call.said[0] == 'Just to check,' and call.state == 'ask', call.said
    print('PASS: offered slots only, read-back before write, negation and interruption cases.')


def demo():
    call = Call()
    for line in ('Hi, can I come in Tuesday at ten?', 'Yes, thanks.'):
        print('Caller:', line)
        call.hear(line)
        print('Agent: ', call.said[-1])
    print('Bookings written:', call.booked)


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        selftest()
    elif not sys.argv[1:]:
        demo()
    else:
        sys.exit(__doc__)
