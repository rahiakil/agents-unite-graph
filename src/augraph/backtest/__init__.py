"""Walk-forward backtest of sentiment trading rules.

Signals use information known at the close of the report session.
The position is entered at the next session open and exited at the
following session open. Parameters are chosen only on dates before
the final six-month holdout.
"""
