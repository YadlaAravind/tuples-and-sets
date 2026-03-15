Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #tuple
>>> a=(2,4.5,"python",5+9j,True,False)
>>> print(a)
(2, 4.5, 'python', (5+9j), True, False)
>>> type(a)
<class 'tuple'>
>>> len(a)
6
>>> a.index(True)
4
>>> a.index(False)
5
>>> a.count("python")
1
>>> #sets
>>> a={2,4.5,"python",5+9j,True,False}
>>> print(a)
{False, True, (5+9j), 2, 4.5, 'python'}
>>> type(a)
<class 'set'>
>>> len(a)
6
>>> a.count(False)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a.count(False)
AttributeError: 'set' object has no attribute 'count'
>>> #union
>>> a={1,2,3,4,5,}
>>> b={8,9,0,1,2,3}
>>> a.union(b)
{0, 1, 2, 3, 4, 5, 8, 9}
>>> b.union(a)
{0, 1, 2, 3, 4, 5, 8, 9}
>>> #intersection
>>> a={1,2,3,4,5,}
... b={8,9,0,1,2,3}
SyntaxError: multiple statements found while compiling a single statement
>>> a={1,2,3,4,5,}
>>> b={8,9,0,1,2,3}
a.intesection(b)
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a.intesection(b)
AttributeError: 'set' object has no attribute 'intesection'. Did you mean: 'intersection'?
a.intersection(b)
{1, 2, 3}
#difference()
a={1,2,3,4,5,}
b={8,9,0,1,2,3}
a.difference(b)
{4, 5}
b.difference(a)
{0, 8, 9}
a={1,2,3,4,5,}
b={8,9,0,1,2,3}
a.update(b)
a
{0, 1, 2, 3, 4, 5, 8, 9}
b.update(a)
b
{0, 1, 2, 3, 4, 5, 8, 9}
#update
a={1,2,3,4}
b={6,7,8,9}
a.update(b)
a
{1, 2, 3, 4, 6, 7, 8, 9}
b.update(a)
a
{1, 2, 3, 4, 6, 7, 8, 9}
a.intersection_update(b)
a
{1, 2, 3, 4, 6, 7, 8, 9}
a
{1, 2, 3, 4, 6, 7, 8, 9}
a={3,4,5,6}
b={5,6,7,8}
a.intersection_update(b)
a
{5, 6}
b.intersection_update(a)
b
{5, 6}
a.difference_update(b)
a
set()
a
set()
b.difference_update(a)
b
{5, 6}
a={1,2,3,4,5,6}
b={5,6,7,8,9,0}
a.symmetric_difference(b)
{0, 1, 2, 3, 4, 7, 8, 9}
b.symmetric_difference9a)
SyntaxError: unmatched ')'
b.symmetric_difference(a)
{0, 1, 2, 3, 4, 7, 8, 9}
a
{1, 2, 3, 4, 5, 6}
a.symmetric_difference(b)
{0, 1, 2, 3, 4, 7, 8, 9}
#pop
a={1,2,3,4}
b={5,6,7,8}
a.pop()
1
a.pop(3)
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    a.pop(3)
TypeError: set.pop() takes no arguments (1 given)
