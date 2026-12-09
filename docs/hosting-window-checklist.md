# Hosting one game night versus staying online all week

If six friends only play on Saturday, keeping a server awake on Tuesday buys them the option to join on Tuesday. Estimate the cost of that option before you decide to leave the PC running.

## Compare two schedules with the same game time

Suppose the group plays for four hours a week. In this example, the server PC draws 75 W during play, 40 W running an empty server, and 2 W in standby. Electricity is $0.24 per kWh. These are example readings for a private server. A full desktop running a game for a remote player can draw a different amount.

Run the calculator from the repository root. Start with one scheduled evening:

```sh
python3 host.py --available 4 --played 4 --waiting-w 40 --playing-w 75 --baseline-w 2 --kwh-price 0.24 --payout 0
```

Its additional electricity cost is about **$0.07 per week**. Because that run compares only four hours, it leaves out standby during the rest of the week. The whole-week billing estimate is about **$0.15** once you add the other 164 hours at 2 W.

Now leave the same machine available for the full week and keep actual play at four hours:

```sh
python3 host.py --available 168 --played 4 --waiting-w 40 --playing-w 75 --baseline-w 2 --kwh-price 0.24 --payout 0
```

The whole-week meter sees 6.86 kWh, or about **$1.65**. Extra availability costs about **$1.50 per week** compared with the scheduled evening. The calculator reports additional electricity against standby. Its “payout after additional electricity” is negative here because this is a private server with zero payout.

## Decide which hours you actually want to offer

- Agree on the next play window with the people who will use it.
- Measure the tower for one evening and during standby. If you also test an empty server, use its measured watts in the second run.
- Ask whether the group used the extra hours before making the longer schedule permanent.

For the rest of the setup, including how to test connections and restore a saved world, see our [home game server walkthrough](https://www.ministryofgaming.com/blog/host-a-game-server-at-home). This calculator repository and the linked guide are published as part of our work on Ministry of Gaming.
