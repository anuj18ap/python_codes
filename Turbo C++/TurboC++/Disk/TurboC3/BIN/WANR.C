#include<stdio.h>
#include<conio.h>
void add (int x,int y);
void main()
{
	  int a,b;
	  clrscr();
	  printf("Enter a:");
	  scanf("%d" , &a);
	  printf("Enter b:");
	  scanf("%d" ,&b);
	  add (a,b);
	  getch();
}
void add(int x,int y)
{
	 int c ;
	 c=x+y;
	 printf("Answer is : %d ",c);
}