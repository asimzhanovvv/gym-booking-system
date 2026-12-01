"""Tests run on a fixed clock: today at 12:00 (Asia/Almaty), still ticking.

Many tests create a class "in 1 hour" and expect it today. Late in the evening that class
would move to the next day, so every test starts its clock at midday."""
from datetime import datetime, time
from unittest import mock

from django.utils import timezone

_real_now = timezone.now


def start_midday_clock(test):
    real = _real_now()
    noon = timezone.make_aware(datetime.combine(timezone.localdate(real), time(12, 0)))
    shift = noon - real
    patcher = mock.patch("django.utils.timezone.now", lambda: _real_now() + shift)
    patcher.start()
    test.addCleanup(patcher.stop)
