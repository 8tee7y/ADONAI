"""ADONAI Starter Utility: Quick Risk/Reward & Position Size Calculator.

Run from the command line:
    python hello.py --account 10000 --risk-pct 1.0 --entry 100 --stop 95 --target 115
"""

import argparse


def calculate_trade_plan(
    account_size: float,
    risk_percent: float,
    entry_price: float,
    stop_price: float,
    target_price: float,
) -> dict[str, float]:
    """Return dollar risk, unit size, and reward-to-risk ratio."""
    if account_size <= 0:
        raise ValueError("account_size must be greater than 0.")
    if not (0 < risk_percent <= 100):
        raise ValueError("risk_percent must be between 0 and 100.")

    stop_distance = abs(entry_price - stop_price)
    if stop_distance == 0:
        raise ValueError("entry_price and stop_price cannot be the same.")

    risk_dollars = account_size * (risk_percent / 100.0)
    position_units = risk_dollars / stop_distance
    reward_distance = abs(target_price - entry_price)
    rr_ratio = reward_distance / stop_distance

    return {
        "risk_dollars": risk_dollars,
        "position_units": position_units,
        "stop_distance": stop_distance,
        "reward_distance": reward_distance,
        "rr_ratio": rr_ratio,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Calculate position size and reward-to-risk ratio."
    )
    parser.add_argument("--account", type=float, default=10000.0, help="Account balance")
    parser.add_argument("--risk-pct", type=float, default=1.0, help="Risk per trade (%%)")
    parser.add_argument("--entry", type=float, default=100.0, help="Entry price")
    parser.add_argument("--stop", type=float, default=95.0, help="Stop-loss price")
    parser.add_argument("--target", type=float, default=115.0, help="Take-profit target")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    plan = calculate_trade_plan(
        account_size=args.account,
        risk_percent=args.risk_pct,
        entry_price=args.entry,
        stop_price=args.stop,
        target_price=args.target,
    )

    print(f"Risk budget:      ${plan['risk_dollars']:.2f}")
    print(f"Stop distance:    {plan['stop_distance']:.2f}")
    print(f"Position size:    {plan['position_units']:.4f} units")
    print(f"Target distance:  {plan['reward_distance']:.2f}")
    print(f"Reward-to-Risk:   1:{plan['rr_ratio']:.2f}")


if __name__ == "__main__":
    main()
