#!/usr/bin/env python3
"""E-commerce profit arithmetic. Standard library only. No network.

  profit.py order input.json          contribution per order for one or more channels
  profit.py discount MARGIN DISCOUNT  extra units needed to earn the same money
  profit.py price-rise MARGIN RISE    units you can lose and still earn the same
  profit.py threshold input.json      compare shipping policies on total contribution
  profit.py cash DIO DSO DPO          cash conversion cycle in days
  profit.py payback CAC MONTHLY       months to recover acquisition cost

MARGIN, DISCOUNT and RISE are shares of the ORIGINAL price, for example 0.6 and 0.2.
See profit-inputs.md for the JSON fields.
"""
import json, sys


def pct(x, name, top=1):
    if not isinstance(x, (int, float)) or isinstance(x, bool) or not 0 <= x <= top:
        raise SystemExit(f"{name} must be a share from 0 to {top}, for example 0.15 for 15%. Got {x!r}")
    return x


def money(x, name):
    if not isinstance(x, (int, float)) or isinstance(x, bool) or x < 0:
        raise SystemExit(f"{name} must be a number of 0 or more. Got {x!r}")
    return x


COSTS = ("product", "packaging", "fulfilment", "shipping_paid_by_seller", "returns_allowance", "fixed_fees")
MARKETING_RATES = ("affiliate_rate", "ads_rate")
KNOWN = {"low", "high", "name", "price", "shipping_paid_by_buyer", "sales_tax_in_price", "fee_rates", "fees_also_on_shipping", "assumed", *COSTS, *MARKETING_RATES}


def order(c):
    name = c.get("name", "channel")
    unknown = set(c) - KNOWN
    if unknown:
        raise SystemExit(f"{name}: unknown fields {sorted(unknown)}")
    missing = [k for k in ("price", "product", "fee_rates") if k not in c]
    if missing:
        raise SystemExit(f"{name}: missing {missing}. Ask for it or enter a labelled assumption.")
    price = money(c["price"], "price")
    if price == 0:
        raise SystemExit(f"{name}: price must be above 0")
    ship_in = money(c.get("shipping_paid_by_buyer", 0), "shipping_paid_by_buyer")
    tax = money(c.get("sales_tax_in_price", 0), "sales_tax_in_price")
    on_ship = c.get("fees_also_on_shipping", [])
    if not isinstance(on_ship, list) or not set(on_ship) <= set(c["fee_rates"]):
        raise SystemExit(f"{name}: fees_also_on_shipping must list names used in fee_rates")
    fees = sum(pct(v, f"fee {k}") * (price + (ship_in if k in on_ship else 0)) for k, v in c["fee_rates"].items())
    costs = sum(money(c.get(k, 0), k) for k in COSTS)
    before = price + ship_in - tax - fees - costs
    marketing = sum(pct(c.get(k, 0), k) for k in MARKETING_RATES) * price
    affiliates = c.get("affiliate_rate", 0) * price
    room = before - affiliates
    return {
        "name": name,
        "platform_fees": round(fees + c.get("fixed_fees", 0), 2),
        "contribution_before_marketing": round(before, 2),
        "share_of_price": round(before / price, 4),
        "contribution_after_marketing": round(before - marketing, 2),
        "most_you_can_pay_for_ads_per_order": round(max(room, 0), 2),
        "break_even_ad_return": round((price + ship_in) / room, 2) if room > 0 else None,
        "assumed_inputs": c.get("assumed", []),
        "not_supplied_treated_as_zero": [k for k in (*COSTS, *MARKETING_RATES) if k not in c],
    }


def compare(rows):
    base = rows[0]["contribution_after_marketing"]
    for r in rows[1:]:
        v = r["contribution_after_marketing"]
        if v <= 0:
            r["vs_first"] = "loses money on each order"
        elif base <= 0:
            r["vs_first"] = "first option loses money, so this one is better at any volume"
        elif v > base:
            r["orders_you_can_lose"] = f"{(1 - base / v) * 100:.1f}%"
        else:
            r["orders_needed_vs_first"] = f"{(base / v - 1) * 100:+.1f}%"
    return rows


def cases(channels):
    """Like-for-like tables: all low cases together, all high cases together."""
    for c in channels:
        for k in ("low", "high"):
            if not isinstance(c.get(k, {}), dict):
                raise SystemExit(f"{c.get('name', 'channel')}: {k} must be a group of fields")
    if not any("low" in c or "high" in c for c in channels):
        return compare([order(c) for c in channels])
    out = {}
    for k in ("low", "high"):
        rows = []
        for c in channels:
            merged = {a: b for a, b in c.items() if a not in ("low", "high")}
            merged["fee_rates"] = {**c.get("fee_rates", {}), **c.get(k, {}).get("fee_rates", {})}
            merged.update({a: b for a, b in c.get(k, {}).items() if a != "fee_rates"})
            rows.append(order(merged))
        out[k + "_case"] = compare(rows)
    lo, hi = out["low_case"], out["high_case"]
    out["decision_flips"] = [a["name"] for a, b in zip(lo, hi) if (a["contribution_after_marketing"] > 0) != (b["contribution_after_marketing"] > 0)]
    return out


def discount(m, d):
    m, d = pct(m, "margin"), pct(d, "discount")
    if d >= m:
        return {"extra_units_needed": None, "note": "The discount is as large as the margin, so every order earns nothing or loses money."}
    return {"extra_units_needed": f"{d / (m - d) * 100:.1f}%"}


def price_rise(m, r):
    m, r = pct(m, "margin"), pct(r, "rise", 10)
    if m + r == 0:
        raise SystemExit("margin and rise cannot both be 0")
    return {"units_you_can_lose": f"{r / (m + r) * 100:.1f}%"}


def threshold(d):
    out = []
    for p in d["policies"]:
        m = pct(p["margin"], "margin")
        per = money(p["aov"], "aov") * m + money(p.get("shipping_income", 0), "shipping_income") - money(p["shipping_cost"], "shipping_cost") - money(p.get("fulfilment", 0), "fulfilment")
        out.append({"name": p["name"], "contribution_per_order": round(per, 2), "total_contribution": round(per * money(p["orders"], "orders"), 2)})
    return sorted(out, key=lambda x: -x["total_contribution"])


def main(a):
    try:
        if len(a) == 2 and a[0] == "order":
            d = json.load(open(a[1], encoding="utf-8"))
            r = cases(d["channels"])
        elif len(a) == 2 and a[0] == "threshold":
            r = threshold(json.load(open(a[1], encoding="utf-8")))
        elif len(a) == 3 and a[0] == "discount":
            r = discount(float(a[1]), float(a[2]))
        elif len(a) == 3 and a[0] == "price-rise":
            r = price_rise(float(a[1]), float(a[2]))
        elif len(a) == 4 and a[0] == "cash":
            r = {"cash_conversion_cycle_days": float(a[1]) + float(a[2]) - float(a[3])}
        elif len(a) == 3 and a[0] == "payback":
            if float(a[2]) <= 0:
                r = {"payback_months": None, "note": "Monthly contribution is zero or negative, so the cost is never recovered."}
            else:
                r = {"payback_months": round(money(float(a[1]), "CAC") / float(a[2]), 1)}
        else:
            raise SystemExit(__doc__)
    except KeyError as e:
        raise SystemExit(f"missing field {e}")
    except (ValueError, OSError) as e:
        raise SystemExit(f"cannot read input: {e}")
    print(json.dumps(r, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
