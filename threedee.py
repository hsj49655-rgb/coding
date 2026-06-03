tot = input("Do you know want to calculate a 3D or 2D shape? ")

##  2D shapes area

if tot == "2D" or tot == "2d":
   shape = input("What 2D shape do you want to find the area of? (circle, square, rectangle etc.) ")
   if shape == "circle":
    radius = float(input("What is the radius of the circle? "))
    print("The area of the circle is: " + str(float(3.14 * (radius ** 2))))
   elif shape == "square":
    side = float(input("What is the length of the side of the square? "))
    print("The area of the square is: " + str(float(side ** 2)))
   elif shape == "rectangle":
    length = float(input("What is the length of the rectangle? "))
    width = float(input("What is the width of the rectangle? "))
    print("The area of the rectangle is: " + str(float(length * width)))
   elif shape == "parallelogram":
    base = float(input("What is the base of the parallelogram? "))
    height = float(input("What is the height of the parallelogram? "))
    print("The area of the parallelogram is: " + str(float(base * height)))
   elif shape == "triangle":
    base = float(input("What is the base of the triangle? "))
    height = float(input("What is the height of the triangle? "))
    print("The area of the triangle is: " + str(float(0.5 * base) * height))
   elif shape == "trapezoid":
    base1 = float(input("What is the length of the first base of the trapezoid? "))
    base2 = float(input("What is the length of the second base of the trapezoid? "))
    height = float(input ("What is the height of the trapezoid? "))
    print("The area of the trapezoid is: " + str(float(((0.5 * base1) + base2) * height)))
   else:
     print("Sorry, I don't know how to calculate the area of that shape.")

## 3D shapes volume

if tot == "3D" or tot == "3d":
   voa = input("Do you want to find the area or volume of a 3D shape? ")
   if voa == "volume":
      shape = input("What 3D shape do you want to find the volume of? ")
      if shape == "cube":
        s = float(input("What is the side length of your cube? "))
        print("The Volume of your cube is " + str(float(s ** 3)) + " units cubed")
      elif shape == "prism":
       b1 = float(input("What is the first base of your prism? "))
       b2 = float(input("What is the second base of your prism? "))
       h = float(input("What is the height of your prism? "))
       print("Your prism's volume is " + str(float((b1 * b2) * h)) + " units cubed")
      elif shape == "cylander":
       r = float(input("What is the radius of your cylander? "))
       h = float(input("What is the height of your cylander? "))
       print ("The volume of your cylander is " + str(float(3.14 * (r ** 2) * h)) + " units cubed")
      elif shape == "cone":
       r = float(input("What is the radius of your cone? "))
       h = float(input("What is the height of your cone? "))
       print("The volume of your cone is " + str(float((1/3) * (3.14 * (r ** 2) * h))) + " units cubed")
      elif shape == "pyramid":
       b1 = float(input("What is the first base of your pyramid? "))
       b2 = float(input("What is the second base of your pyramid? "))
       h = float(input("What is the height of your pyramid? "))
       print("The volume of your pyramid is " + str(float((1/3) * ((b1 * b2) * h))) + " units cubed")
      elif shape == "sphere":
       r = float(input("What is the radius of your sphere? "))
       print("The volume of your sphere is " + str(float((4/3) * (3.14 * (r ** 3)))) + " units cubed")
      else:
       print("I dont know how to calculate the volume of that.")

## for finding area

   elif voa == "area":
      shape = input("What 3D shape do you want to find the area of? ")
      if shape == "cube":
       s = float(input("What is the side length of your cube? "))
       print("The surface area of your cube is " + str(float(6 * (s ** 2))) + " units squared")
      elif shape == "right prism":
       l = float(input("What is the length of your prism? "))
       w = float(input("What is the width of your prism? "))
       h = float(input("What is the height of your prism? "))
       print("The surface area of your prism is " + str(float((2 * (l * w)) + (2 * (h * w)) + (2 * (l * h)))) + " units squared")
      elif shape == "right pyramid":
       s = float(input("What is the side length of your pyramid? "))
       l = float(input("What is the slant height of your pyramid? "))
       print("The surface area of your pyramid is " + str(float((s ** 2) + 2 * s * l)) + " units squared")
      elif shape == "sphere":
       r = float(input("What is the radius of your sphere? "))
       print("The surface area of your sphere is " + str(float(4 * (3.14 * (r ** 2)))) + " units squared")
      elif shape == "cylander":
       r = float(input("What is the radius of your cylander? "))
       h = float(input("What is the height of your cylander? "))
       print("The surface area of your cylander is " + str(float(2 * (3.14 * (r ** 2)) + 2 * (3.14 * (r * h)))) + " units squared")
      elif shape == "cone":
       r = float(input("What is the radius of your cone? "))
       l = float(input("What is the slant height of your cone? "))
       print("The surface area of your cone is " + str(float((3.14 * (r ** 2)) + (3.14 * (r * l)))) + " units squared")
   else:
       print("I dont know what that means.")