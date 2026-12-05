#include<stdio.h>
#include<conio.h>
void main()
{
	  int choice;
	  clrscr();
	  printf("-------WELCOME TO KSV HOTEL-------\n");
	  printf("Please choose from the menu below :\n");
	  printf("1. Breakfast\n");
	  printf("2. Lunch\n");
	  printf("3. Dinner\n");
	  printf("4. Beverages\n");
	  printf("5. Exit\n");
	  printf("Enter your choice:");
	  scanf("%d" , &choice);

	  switch(choice)
	  {
	  case 1:
		 printf("\n------Breakfast Menu---------\n");
		 printf("1. Pancakes - $5.99\n");
		 printf("2. Paratha - $4.99\n");
		 printf("3. French Fries - $6.49\n");
		 printf("4. Coffee - $1.99\n");
		 break;
	 case 2:
		 printf("\n--------Lunch Menu------------\n");
		 printf("1. Burger - $8.99\n");
		 printf("2. Caesar Salad - $7.99\n");
		 printf("3. Grilled Sandwich - $6.99\n");
		 printf("4. Soda - $1.99\n");
	 case 3:
		 printf("\n--------Dinner Menu---------\n");
		 printf("1. Paneer Anagara - $14.99\n");
		 printf("2. Sev-tomato - $12.99\n");
		 printf("3. Nan - $13.99\n");
		 printf("4. Wine - $4.99\n");
		 break;
	 case 4:
		 printf("\n-------Beverages Menu------\n");
		 printf("1. Tea - $1.49\n");
		 printf("2. coffee - $1.99\n");
		 printf("3. Smoothie - $3.99\n");
		 printf("4. Juice - $2.49\n");
		 break;
	 case 5:
		 printf("Thank you for visiting! Have a great day!\n");
		 break;
	 default:
		 printf("Invalid choice. Please select a valid option");
	 }
	 getch();
	 }