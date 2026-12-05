#include<stdio.h>
#include<conio.h>
void fun1();
void fun2();
void fun3();
void main()
{
	   clrscr();
	   printf("Before fun 1:");
	   fun1();
	   printf("\n bye bye void main");
	   getch();
}
void fun1()
{
	   printf("\n Welcome to Function 1");
	   fun2();
	   printf("\n bye bye function 1");
}
void fun2()
{
	   printf("\n Welcome to Function 2");
	   fun3();
	   printf("\n bye bye function 2");
}
void fun3()
{
	   printf("\n Welcome to Function 3");
	   printf("\n bye bye function 3");
}





