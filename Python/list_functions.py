stuff = {'rope': 1, 'torch': 6, 'gold coin': 42, 'arrow': 12}
dragonLoot = ['gold coin', 'dagger', 'gold coin', 'gold coin', 'ruby']

def displayInventory(inventory):
    total_items = 0 
    print("Inventory:")
    for k, v in inventory.items():
        print( f'{v} {k}')
        total_items = total_items + v
    print("Total items in inventory:" + str(total_items))

displayInventory(stuff)

def addToInventory(inventory, addeditems):
    new_inv = inventory.copy()
    for item in addeditems:
        new_inv[item] = new_inv.get(item, 0) + 1
    return new_inv

new_inv = addToInventory(stuff, dragonLoot)
displayInventory(new_inv)