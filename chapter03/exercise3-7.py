guest_list =['neo','noble', 'mashudu']
print('Hi '+ guest_list[0]+ ' you are invited to my dinner')
print('Hi '+ guest_list[1]+ ' you are invited to my dinner')
print('Hi '+ guest_list[2]+ ' you are invited to my dinner')

print('I found a bigger table')
guest_list.insert(0, 'tumiso')
guest_list.insert(2, 'maanda')
guest_list.append('sam')

print(guest_list)

print(guest_list[0]+ ', you are invited')
print(guest_list[1]+ ', you are invited')
print(guest_list[2]+ ', you are invited')
print(guest_list[3]+ ', you are invited')
print(guest_list[4]+ ', you are invited')
print(guest_list[5]+ ', you are invited')

print('two more people are invited')

remove_guest = guest_list.pop(0)
print('You are not invited ' +remove_guest)

remove_guest = guest_list.pop(0)
print('You are not invited '+remove_guest)

remove_guest = guest_list.pop(0)
print('You are not invited ' +remove_guest)

remove_guest = guest_list.pop(0)
print('You are not invited ' +remove_guest)

print('You are still invited '+ guest_list[0])
print('You are still invited '+ guest_list[1])

del guest_list[0]
del guest_list[0]

print(guest_list)
