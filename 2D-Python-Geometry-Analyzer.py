#Simonson Thomas
#300402822
#ITI 1120
#Assignment 6

class Point:
    'class that represents a point in the plane'

    def __init__(self, xcoord=0, ycoord=0):
        ''' (Point,number, number) -> None
        initialize point coordinates to (xcoord, ycoord)'''
        self.x = xcoord
        self.y = ycoord

    def setx(self, xcoord):
        ''' (Point,number)->None
        Sets x coordinate of point to xcoord'''
        self.x = xcoord

    def sety(self, ycoord):
        ''' (Point,number)->None
        Sets y coordinate of point to ycoord'''
        self.y = ycoord

    def get(self):
        '''(Point)->tuple
        Returns a tuple with x and y coordinates of the point'''
        return (self.x, self.y)

    def move(self, dx, dy):
        '''(Point,number,number)->None
        changes the x and y coordinates by dx and dy'''
        self.x += dx
        self.y += dy

    def __eq__(self, other):
        '''(Point,Point)->bool
        Returns True if self and other have the same coordinates'''
        return self.x == other.x and self.y == other.y
    def __repr__(self):
        '''(Point)->str
        Returns canonical string representation Point(x, y)'''
        return 'Point('+str(self.x)+','+str(self.y)+')'
    def __str__(self):
        '''(Point)->str
        Returns nice string representation Point(x, y).
        In this case we chose the same representation as in __repr__'''
        return 'Point('+str(self.x)+','+str(self.y)+')'

class Rectangle:

    def __init__(self, point1 = Point(), point2 = Point(), colour = "red"):
        '''
        (rectangle, point, point, string) --> (None)
        Initialize rectangle bounds and colour
        '''
        self.p1 = point1
        self.p2 = point2
        self.col = colour
    def get_bottom_left(self):
        '''
        (Rectangle) --> (Point)
        Returns the bottom left point of the rectangle
        '''
        return self.p1
    def get_top_right(self):
        '''
        (Rectangle) --> (Point)
        Returns the top right point of the rectangle
        '''
        return self.p2
    def reset_color(self, colour):
        '''
        (Rectangle, string) --> (None)
        Changes color of a rectangle
        '''
        self.col = colour
    def get_color(self):
        '''
        (Rectangle) --> (None)
        Returns the current color of the rectangle
        '''
        return self.col
    def move(self,dx = 0,dy = 0):
        '''
        (Rectangle, int, int) --> (None)
        Moves the rectangle to the right dx units and up dy units
        '''
        self.p1.x+=dx
        self.p2.x+=dx
        self.p1.y+=dy
        self.p2.y+=dy
    def __str__(self):
        '''
        (Rectangle) --> (String)
        Returns a string representation in sentence form
        '''
        return f"I am a {self.col} rectangle with bottom left corner at {self.p1} and top right corner at {self.p2}"
    def __repr__(self):
        '''
        (Rectangle) --> (String)
        Returns a string representation  in the form Rectangle(point1,point2,colour)
        '''
        return f"Rectangle({self.p1},{self.p2},{self.col})"
    def __eq__(self,other):
        '''
        (Rectangle, Rectangle) --> (Bool)
        Checks if both rectangles have all the same parameters
        '''
        if(self.p1==other.p1 and self.p2==other.p2 and self.col==other.col):
            return True
        else:
            return False
    def get_perimeter(self):
        '''
        (Rectangle) --> (Integer)
        Calculates the perimeter of a rectangle
        '''
        return 2*((p2.x-p1.x)+(p2.y-p1.y))
    def get_area(self):
        '''
        (Rectangle) --> (Integer)
        Calculates the area of a rectangle
        '''
        return (p2.x-p1.x)*(p2.y-p1.y)
    def contains(self, op):
        '''
        (Rectangle, Point) --> (Bool)
        Checks if a given point can be found inside a rectangle
        '''
        if (self.p1.x <= op.x <= self.p2.x):
            if (self.p1.y <= op.y <= self.p2.y):
                return True
        return False
    def intersects(self, oRec):
        '''
        (Rectangle, Rectangle) --> (Bool)
        Checks if 2 rectangles have any overlapping sections
        '''
        if (self.p1.x >= oRec.p2.x or oRec.p1.x>=self.p2.x):
            return False
        if (self.p1.y >= oRec.p2.y or oRec.p1.y>=self.p2.y):
            return False
        return True

class Canvas:

    def __init__(self,ListRec=[]):
        '''(Canvas, List)-->(none)
        Initializes the Canvas as a list of rectangles'''
        self.lr = ListRec
    def __len__(self):
        """(Canvas)-->(int)
            returns the length of the list connected to the canvas
        """
        return len(self.lr)
    def add_one_rectangle(self,other):
        """(Canvas, Rectangle) --> (None)
        Add a rectangle to ListRec"""
        self.lr.append(other)
    def count_same_color(self, col):
        """(Canvas, string) --> (int)
        Returns the amount of elements with the color col
        """
        count=0
        for i in self.lr:
            if i.get_color()==col:
                count+=1
        return count
    def total_perimeter(self):
        """(Canvas)-->(int)
        return sum of the perimeters of all rectangles
        """
        tp = 0
        for i in self.lr:
            tp+=i.get_perimeter()
        return tp
    def min_enclosing_rectangle(self):
        """(Canvas)-->(Rectangle)
        Returns the smallest possible rectangle which can contain all the rectangles of Canvas
        """
        lx = []
        ly = []
        for i in self.lr:
            lx.append(self.lr.get_bottom_left().x)
            lx.append(self.lr.get_top_right().x)
            ly.append(self.lr.get_bottom_left().y)
            ly.append(self.lr.get_top_right().y)
        minP = Point(min(lx),min(ly))
        maxP = Point(max(lx),max(ly))
        return Rectangle(minP, maxP)
    
    def common_point(self):
        """(Canvas)-->(Bool)
        Sees if there is a point that intersects with every rectangle
        """
        for i in self.lr:
            for j in self.lr:
                if not i.intersects(j):
                   return False
        return True
