started libraries lecture week-4 of the cs50p course.
concepts included modules, packages, imports, from, pip, apis, json, requests, command line argument, slices, cowsay
Started Unit Tests:
Testing script, assert keyword
Unit testing = Testing individual units(functions) of a program
Learnt something very useful, one crucial practice towards writing better(and conventional) code involves making it testable thus we should not try to print things in the code, instead as much as possible a function should always return value, which is used later as per usecase. Thus the caller of the function decides how to use the returned value of the called function 

The bug found in fuel.py while testing shows the importance of order of checking conditionals. for the case of 1/0, which ideally should be caught by the zero division error, was caught by the value error as it also passes the x > y check.