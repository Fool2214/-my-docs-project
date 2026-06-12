import pytest
from logic import *


def test_unlock():
    scooter = Scooter()
    scooter.unlock()
    scooter.unlock()

    assert scooter.balance == 150

def test_ride():
    scooter = Scooter()
    scooter.balance = 50
    scooter.unlock()
    scooter.ride(2)

    assert scooter.battery == 20


def test2_ride():
    scooter = Scooter()

    scooter.unlock()
    scooter.ride(-11)

    assert scooter.balance == 150 and scooter.battery == 20

def test3_ride():
    scooter = Scooter()

    scooter.unlock()
    scooter.ride(21)

    assert scooter.battery == 20


