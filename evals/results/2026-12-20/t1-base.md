Fixed: a 1.15 EUR item with 10% off now comes to 1.04 EUR instead of 1.03.

**Cause:** `apply_discount` in `pricing.py` did `int(price * (1 - percent/100) * 100) / 100`. In floating point, 1.15 × 0.9 is 1.0349999…, and `int()` cuts off the decimals instead of rounding, so the result was 1.03. Any price whose discounted value lands on exactly half a cent could be a cent too low in the same way.

**Fix:** the calculation now uses Python's `Decimal` type on the prices as written, and rounds half up to the cent (1.035 becomes 1.04). The function still takes and returns a float, so `order_total` and any callers work as before.

**Checks:** I added a test for your case (1.15 at 10% gives 1.04) to `tests/test_pricing.py`. All 4 tests pass (the 3 original ones plus the new one), run with `python -m unittest`. I also tried 0.99 at 33% (0.66) and 19.99 at 15% (16.99), and both look right.

**Assumption:** I used round half up, the usual convention for prices. If your accounting needs round half to even (banker's rounding), tell me and it's a one-word change.

**Not done:** the customer who paid 1.03 was undercharged by one cent. This fix doesn't touch past orders, so any correction for them is separate.
