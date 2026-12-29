#!/usr/bin/env python3
"""How a message reaches everyone in a group, by the rules of docs/blood_communicator_manual/07_reliable_groups.md, and
by those of today, where its writer brings it to each member. It is a model: no Hero is called. A few seconds.

    scripts/group_simulation.py
"""
import random, statistics

COPIES, TELL, LOST = 3, 3, 0.05     # copies before a message is safe; whom one tells that has news; calls that fail


class Group:
    """Each Hero has, for each writer, all messages up to a number. That is all it must know to see what it lacks."""
    def __init__(self, size, rng):
        self.size, self.rng = size, rng
        self.have = [[0] * size for _ in range(size)]
        self.news = [0] * size                  # how many it must still tell that it has something new
        self.sent = [0] * size                  # messages that each Hero has sent, to see who does the work
        self.on = [True] * size

    def meet(self, a, b):
        """a calls b, and both have after it what one of them had. False when b is off or the call is lost."""
        if a == b or not self.on[b] or self.rng.random() < LOST: return False
        x, y = self.have[a], self.have[b]
        if x != y:
            to_b, to_a = sum(max(0, p - q) for p, q in zip(x, y)), sum(max(0, q - p) for p, q in zip(x, y))
            self.sent[a] += to_b
            self.sent[b] += to_a
            new = [max(p, q) for p, q in zip(x, y)]
            self.have[a], self.have[b] = new, list(new)
            if to_a: self.news[a] = TELL
            if to_b: self.news[b] = TELL
        return True

    def write(self, a):
        """The writer brings it to others until there are enough copies, and may be off after that. How many there are."""
        self.have[a][a] += 1
        others = [i for i in range(self.size) if i != a]
        self.rng.shuffle(others)
        copies = 1
        for b in others:
            if copies == COPIES: break
            copies += self.meet(a, b)
        return copies

    def round(self, now, every):
        for a in range(self.size):
            if not self.on[a]: continue
            if self.news[a]:
                self.news[a] -= 1
                self.meet(a, self.rng.randrange(self.size))
            elif (now + a) % every == 0:        # also without news: this is what makes it sure
                self.meet(a, self.rng.randrange(self.size))


def all_there(size, runs=60):
    """Everyone is on. Rounds of a second until all have it, and how many times the writer sent it."""
    took, writer, busiest = [], [], []
    for run in range(runs):
        g = Group(size, random.Random(run))
        g.write(0)
        now = 0
        while any(h[0] == 0 for h in g.have):
            now += 1
            g.round(now, 30)
        took.append(now); writer.append(g.sent[0]); busiest.append(max(g.sent))
    return statistics.median(took), max(took), statistics.mean(writer), max(busiest)


def real_days(size, hours, days=30, runs=5, away=0, keeper=False):
    """Each is on for `hours` a day, at an hour of their own, one day in five not at all. `away` Heroes come back only on
    the last days. A `keeper` is one that is always on. Steps of a minute. A tenth of all write once a day. Hours until all have a message, both ways."""
    ours, today, soonest, never_ours, never_today, count, thin = [], [], [], 0, 0, 0, 0
    for run in range(runs):
        rng = random.Random(1000 + run)
        g = Group(size, rng)
        start = [rng.randrange(1440) for _ in range(size)]
        off = [{d for d in range(days) if rng.random() < 0.2} for _ in range(size)]
        for i in range(away): off[size - 1 - i] = set(range(days - 5))
        length = int(hours * 60)
        is_on = lambda i, m: (keeper and i == 0) or (m - start[i]) % 1440 < length and (m - start[i]) // 1440 not in off[i]
        plan = {}
        for d in range(days - 14):
            for a in rng.sample(range(size - away), max(1, size // 10)):
                if d not in off[a]: plan.setdefault(d * 1440 + start[a] + rng.randrange(length), []).append(a)
        open_, total = [], days * 1440
        for m in range(total):
            for i in range(size): g.on[i] = is_on(i, m)
            for a in plan.get(m, []):
                thin += g.write(a) < COPIES
                open_.append((a, g.have[a][a], m))
                count += 1
                # No rules can be faster than the moment the last member comes on.
                soonest.append(max(next((x for x in range(m, total, 5) if is_on(b, x)), total) - m for b in range(size)) / 60)
                # Today: each member waits until the writer and they are on at the same time, at most 7 days.
                worst = 0
                for b in range(size):
                    if b == a: continue
                    t = next((x for x in range(m, min(total, m + 7 * 1440), 5) if is_on(a, x) and is_on(b, x)), None)
                    if t is None: never_today += 1; worst = None; break
                    worst = max(worst, t - m)
                if worst is not None: today.append(worst / 60)
            g.round(m, 2)
            if m % 5 == 0 and open_:
                left = []
                for a, n, at in open_:
                    if all(h[a] >= n for h in g.have): ours.append((m - at) / 60)
                    else: left.append((a, n, at))
                open_ = left
        never_ours += len(open_)
    middle = lambda x: f"{statistics.median(x):.0f}" if x else "-"
    worst = lambda x: f"{max(x):.0f}" if x else "-"
    return count, thin, middle(soonest), middle(ours), worst(ours), never_ours, middle(today), worst(today), never_today


def one(job): return job[0](*job[1])


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    first = [(all_there, (n,)) for n in (5, 10, 50, 200)]
    second = [(real_days, (n, h, 30, 5, a, k)) for n, h, a, k in ((10, 12, 0, False), (10, 8, 0, False), (10, 8, 0, True), (50, 8, 0, False), (50, 3, 0, False), (50, 3, 0, True), (50, 8, 2, False))]
    with ProcessPoolExecutor(4) as pool: found = list(pool.map(one, first + second))
    print("All are on, 1 call in 20 fails. Rounds of a second.")
    print("members | rounds until all have it: middle, worst | the writer sent it | the busiest Hero sent it | today the writer sends it")
    for (_, (n,)), (mid, top, w, b) in zip(first, found): print(f"{n:7} | {mid:4.0f} {top:4} | {w:4.1f} | {b:3} | {n - 1}")
    print("\nReal days. Hours until all have it.")
    print("members, hours on a day, away 25 days, one is always on | messages, with fewer than 3 copies at once | the last member comes on: middle | these rules: middle, worst, never | today: middle, worst, never")
    for (_, (n, h, _, _, a, k)), (c, thin, soon, om, ow, on, tm, tw, tn) in zip(second, found[len(first):]):
        print(f"{n:3} {h:3} {a:2} {'yes' if k else '   '} | {c:4} {thin:4} | {soon:>4} | {om:>4} {ow:>4} {on:4} | {tm:>4} {tw:>4} {tn:4}")
