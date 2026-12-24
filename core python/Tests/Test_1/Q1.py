# wirite program to find area and perimeter of the following figure (Accept the length , bredth and radius from user)
l= int (input('Enter the length:'))
b= int (input('Enter the bredth:'))
r= int (input('Enter the radius:'))

area_rectangle = l * b
area_semicircle = 3.14*r*r/2
total_area= area_rectangle + area_semicircle
perimrtale=2 * l + b+ 3.14*r
print('area=', total_area)
print('perimeter=', perimrtale)
