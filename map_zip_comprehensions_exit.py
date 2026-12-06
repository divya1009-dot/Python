items=['pencil','eraser','scissors','sharpener','ruler']
cnt=[5,2,0,8,9]
inventory={item : cnt for item, cnt in zip(items,cnt)}
print('full inventory : ',inventory)
full_invnt=[item for item in items if inventory[item]>0]
print(full_invnt)
chosen_item=input('which item do you want to buy')
if chosen_item not in inventory or inventory[chosen_item]==0:
    print(f"{chosen_item} is out of stock, stopping the checkout")
    exit()
prices=[10, 5, 8, 15, 4]
mark_up=int(input('by how much do you want to mark up the prices ? '))
markedup_prices=list(map(lambda p: p+mark_up,prices))
print('marked up prices : ',markedup_prices)
item_index=items.index(chosen_item)
chosen_price=markedup_prices[item_index]
print(f'the price of {chosen_item} is {chosen_price}')
inventory[chosen_item]-=1
print(inventory,'\n\n')
print("=====Stationary School Summary=====")