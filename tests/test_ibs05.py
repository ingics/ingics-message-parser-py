import context
import json
from igsparser import MessageParser


def test_ibs05():
    message = '$GPRP,EAC653D3AA8E,CCB97E7361A4,-44,02010612FF2C0883BC290101AAAAFFFF000030000000'

    def handler(data, index):
        msd = data.advertisement.manufacturerData
        assert msd.type == 'iBS05'
        assert msd.events.button is True
    MessageParser.parse(message, handler)


def test_ibs05h():
    messages = {'data': [
            '$GPRP,FDB69134E063,F008D1789200,-75,02010612FF2C0883BC2D0100AAAA04000000310A1000',
            '$GPRP,FDB69134E063,F008D1789200,-75,02010612FF2C0883BC2D0101AAAA04000000310A1000',
            '$GPRP,FDB69134E063,F008D1789200,-75,02010612FF2C0883BC2D0104AAAA01800000310A1000',
    ]}

    def handler(data, index):
        msd = data.advertisement.manufacturerData
        assert msd.type == 'iBS05H'
        assert msd.battery == 3.01
        if index == 0:
            assert msd.counter == 4
            assert msd.events.button is False
            assert msd.events.hall is False
        elif index == 1:
            assert msd.counter == 4
            assert msd.events.button is True
            assert msd.events.hall is False
        elif index == 2:
            assert msd.counter == 32769
            assert msd.events.button is False
            assert msd.events.hall is True
    MessageParser.parse(json.dumps(messages), handler)


def test_ibs05t():
    message = '$GPRP,EAC653D3AA8D,CCB97E7361A4,-44,02010612FF2C0883BC4A0100A10AFFFF000032000000'

    def handler(data, index):
        msd = data.advertisement.manufacturerData
        assert msd.type == 'iBS05T'
        assert msd.battery == 3.3
        assert msd.temperature == 27.21
    MessageParser.parse(message, handler)


def test_ibs05g():
    message = '$GPRP,EAC653D3AA8C,CCB97E7361A4,-44,02010612FF2C0883BC290102AAAAFFFF000033000000'

    def handler(data, index):
        msd = data.advertisement.manufacturerData
        assert msd.type == 'iBS05G'
        assert not hasattr(msd, 'counter')
        assert msd.events.moving is True
    MessageParser.parse(message, handler)


def test_ibs05g_no_counter():
    messages = [
        '$GPRP,EAC653D3AA8C,CCB97E7361A4,-44,02010612FF2C0883BC4A0102AAAAFFFF0000330A1000',
        '$GPRP,EAC653D3AA8C,CCB97E7361A4,-44,02010612FF2C0883BC4A0102AAAA05000000330A1000',
    ]

    def handler(data, index):
        msd = data.advertisement.manufacturerData
        assert msd.type == 'iBS05G'
        assert msd.battery == 3.3
        assert not hasattr(msd, 'counter')
        assert msd.events.moving is True
        assert msd.events.button is False

    for message in messages:
        MessageParser.parse(message, handler)


def test_ibs05i():
    message = '$RSPR,EB8C79A8F138,F008D1789200,-89,12FF2C0883BC350100AAAAFFFF000035030000,1639557006.811'

    def handler(data, index):
        msd = data.advertisement.manufacturerData
        assert msd.type == 'iBS05i'
        assert msd.battery == 3.09
        assert msd.events.button is False
    MessageParser.parse(message, handler)

    message2 = '$RSPR,EB8C79A8F138,F008D1789200,-89,12FF2C0883BC350101AAAAFFFF000035030000,1639557006.811'

    def handler2(data, index):
        msd = data.advertisement.manufacturerData
        assert msd.type == 'iBS05i'
        assert msd.events.button is True
    MessageParser.parse(message2, handler2)


def test_ibs05rg():
    message = '$GPRP,806FB0C9963F,C3674946C293,-71,0201061BFF2C0886BC3E110A00F4FF00FF1600F6FF00FF1400F6FF08FF1704,1586245829'

    def handler(data, index):
        msd = data.advertisement.manufacturerData
        assert msd.type == 'iBS05RG'
        assert msd.battery == 3.18
        assert msd.events.moving is True
        assert msd.accels[0].x == 10
        assert msd.accels[1].y == -10
        assert msd.accels[2].z == -248
    MessageParser.parse(message, handler)
