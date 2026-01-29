from gilded_rose import GildedRose, Item, AgedBrie, BackstagePasses, Sulfuras, RegularItem
import pytest

def test_foo():
    item = Item("foo", 0, 0)
    gilded_rose = GildedRose([item])
    gilded_rose.update_quality()
    assert item.name == "foo"

@pytest.mark.parametrize("item,expected_output",[
    (
        AgedBrie(0, 0),AgedBrie(-1, 2),
    ),
    (
        AgedBrie(1, 50),AgedBrie(0, 50),
    ),
    (
        AgedBrie(1, 0),AgedBrie(0, 1),
    ),
    (
        BackstagePasses(15, 0),BackstagePasses(14, 1),
    ),
    (
        BackstagePasses(10, 0),BackstagePasses(9, 2),
    ),
    (
        BackstagePasses(5, 0),BackstagePasses(4, 3),
    ),
    (
        BackstagePasses(5, 50),BackstagePasses(4, 50),
    ),
    (
        BackstagePasses(-1, 50),BackstagePasses(-2, 0),
    ),
    (
        RegularItem("Foo", -1, 1),RegularItem("foo", -2, 0),
    ),
    (
        RegularItem("Foo", -1, 0),RegularItem("foo", -2, 0),
    ),
    (
        RegularItem("Foo", 0, 2),RegularItem("foo", -1, 0),
    ),
    (
        Sulfuras(0, 2),Sulfuras(0, 2),
    ),
    (
        Sulfuras(-1, 2),Sulfuras(-1, 2),
    ),
]
 
)
def test_update_item(item, expected_output):
    gilded_rose = GildedRose([item])
    gilded_rose.update_quality()

    assert item.sell_in == expected_output.sell_in
    assert item.quality == expected_output.quality

    print(item)

