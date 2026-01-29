from gilded_rose import GildedRose, Item
import pytest

def test_foo():
    item = Item("foo", 0, 0)
    gilded_rose = GildedRose([item])
    gilded_rose.update_quality()
    assert item.name == "foo"

@pytest.mark.parametrize("item,expected_output",[
    (
        Item("Aged Brie", 0, 0),Item("foo", -1, 2),
    ),
    (
        Item("Aged Brie", 1, 50),Item("foo", 0, 50),
    ),
    (
        Item("Aged Brie", 1, 0),Item("foo", 0, 1),
    ),
]
)
def test_aged_brie_ok(item, expected_output):
    gilded_rose = GildedRose([item])
    gilded_rose.update_quality()

    assert item.sell_in == expected_output.sell_in
    assert item.quality == expected_output.quality
