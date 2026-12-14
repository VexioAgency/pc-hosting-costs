# What does an empty hour cost a PC host?

Suppose your gaming PC waits for six hours and runs a game for two. Your meter sees all eight. Your payout covers two. How much paid playtime would cover the electricity?

If the PC is already yours and you could sell it today, use the [sell-or-host worksheet](docs/sell-or-host.md) to work out how many paid hours would make waiting worthwhile. Try the [sell-or-rent calculator](https://vexioagency.github.io/pc-hosting-costs/sell-or-rent/) to compare your own figures.

The [browser calculator](https://vexioagency.github.io/pc-hosting-costs/) can save the current inputs and results as a CSV. Calculate each scenario before downloading it. The download stays on your device.

This small offline calculator is part of our work on Ministry of Gaming. It runs with Python 3.9+ and uses no network connection or third-party libraries. All numbers below are invented examples in USD. Replace them with your own meter readings and payout.

```sh
python3 host.py --available 8 --played 2 --waiting-w 55 --playing-w 300 --baseline-w 2 --kwh-price 0.25 --payout 0.50
```

The tower uses 0.930 kWh. If left asleep at 2 W it would have used 0.016 kWh. Hosting adds 0.914 kWh, or $0.2285. Two hours at $0.50 after platform fees leave $0.7715 after additional electricity. Spread across the evening, that is about 9.6 cents per available hour.

## Before you count an hour as available

A PC that needs your intervention halfway through a session can tie up an evening. Try a dry run before opening the calendar. Use a separate test account and check what happens after a restart. Stop if the guest can reach personal files. The [pre-session safety rehearsal](https://www.ministryofgaming.com/blog/rent-out-pc-safely) covers the handoff.

Then run a trial while someone else uses your home connection. Record upload throughput and latency before and during the test. If a backup makes a session unplayable, exclude that window from the schedule and rerun the calculation. The [upload test walkthrough](https://www.ministryofgaming.com/blog/internet-upload-speed) helps distinguish line speed from usable capacity.

## Get three readings at the wall

Keep the same equipment plugged into the meter in every state. Record start and end kWh and elapsed minutes while waiting, while playing and during the alternative you would actually choose. Compute average watts as 60,000 times the change in kWh divided by minutes. A meter displaying only 0.01 kWh can sit still for a long time at 2 W. Leave it overnight or report a range. See [the meter resolution example](https://www.ministryofgaming.com/blog/gaming-pc-electricity).

Use a baseline of zero to charge hosting for the entire measured bill. A baseline of 55 W in this example means the PC would have stayed awake anyway. The difference changes your decision even though the utility bill stays the same.

## Price a second offer

Use the amount you keep per paid hour after platform fees, before electricity. If a transfer combines several sessions, match it to their dates first. [Reconciling a host payout](https://www.ministryofgaming.com/blog/gaming-pc-host-payouts) explains which hours belong in the denominator.

Try raising the payout to $0.75 and cutting paid time to one hour. The result falls to $0.58275 after incremental power. The higher rate must sell about 1.27 hours to match the first offer. That threshold gives you a question to test against real bookings. See [the rental pricing comparison](https://www.ministryofgaming.com/blog/gaming-pc-rental-price) for a longer trial.

## Where the threshold comes from

Waiting cost equals available hours × (waiting watts − baseline watts) × price per kWh / 1000. Each paid hour replaces an hour of waiting. Its contribution is the payout minus (playing watts − waiting watts) × price per kWh / 1000. Divide waiting cost by that contribution to get the minimum paid hours, provided the contribution is positive.

Use one run per tariff window and add the monetary results. A threshold for a cheap overnight window cannot be applied to a whole day at peak rates. The model leaves out wear, tax, support time and fixed costs. It assumes constant average power in each state and makes no forecast of demand.

## Can a spare SSD pay for itself?

The $0.7715 left after additional electricity in the first example would take 63 identical evenings to recover a $48 drive. Divide the drive cost by the amount left from a typical evening and round up. If the rig earns nothing after power, the purchase has no payback in that scenario.

Keep the cost of the drive separate from the electricity estimate. A drive you already own and could sell still has an opportunity cost. If the payout accrues as credits, check when you can actually withdraw them before treating the estimate as cash in hand.

See the [RTX 3060 SSD payback example](https://www.ministryofgaming.com/blog/rtx-3060-hosting-ssd-cost) for a monthly comparison between reusing a drive and buying one.
