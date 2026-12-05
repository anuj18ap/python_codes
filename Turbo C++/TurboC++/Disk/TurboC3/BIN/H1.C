#include<stdio.h>
#include<conio.h>
void main()
{
	 long int n;
	 clrscr();
	 printf("Enter your number:");
	 scanf("%1d",&n);
	 if(n%9==0)
	 {
		printf("\nThis number is magic number:");
		}
		else
		{
		printf("\nThis number is not magic number:");
		}
		getch();
}