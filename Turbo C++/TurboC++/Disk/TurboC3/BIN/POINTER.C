#include<stdio.h>
#include<conio.h>
void main()
{
	int x=10,y,*z;
	clrscr();
	printf("\n value of x is:%d",x);
	printf("\n memory address of x is:%u",&x);

	z=&x;
	printf("\n\nvalue of z is: %u",z);
	printf("\n memory address of z is:%u",&z);
	printf("\n value of *z is:%d",*z);

	y=*z;
	printf("\n\n value of y is:%d",y);
	printf("\n memory address of y is:%u",&y);
	getch()
	{