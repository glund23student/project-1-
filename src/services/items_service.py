from models.item import Item

items: list[Item]= []


def list_items():
    return items

def create_item(item: Item):
    items.append(item)
    return item