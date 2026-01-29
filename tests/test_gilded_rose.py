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
    (
        Item("Backstage passes to a TAFKAL80ETC concert", 15, 0),Item("foo", 14, 1),
    ),
    (
        Item("Backstage passes to a TAFKAL80ETC concert", 10, 0),Item("foo", 9, 2),
    ),
    (
        Item("Backstage passes to a TAFKAL80ETC concert", 5, 0),Item("foo", 4, 3),
    ),
    (
        Item("Backstage passes to a TAFKAL80ETC concert", 5, 50),Item("foo", 4, 50),
    ),
    (
        Item("Backstage passes to a TAFKAL80ETC concert", -1, 50),Item("foo", -2, 0),
    ),
    (
        Item("Foo", -1, 1),Item("foo", -2, 0),
    ),
    (
        Item("Foo", -1, 0),Item("foo", -2, 0),
    ),
    (
        Item("Foo", 0, 2),Item("foo", -1, 0),
    ),
    (
        Item("Sulfuras, Hand of Ragnaros", 0, 2),Item("foo", 0, 2),
    ),
    (
        Item("Sulfuras, Hand of Ragnaros", -1, 2),Item("foo", -1, 2),
    ),
]
 
)
def test_update_item(item, expected_output):
    gilded_rose = GildedRose([item])
    gilded_rose.update_quality()

    assert item.sell_in == expected_output.sell_in
    assert item.quality == expected_output.quality

    print(item)

