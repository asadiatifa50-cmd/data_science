import numpy as np 

sales = np.array([
    [120, 150, 135, 170],
    [ 80, 95, 110, 105],
    [200, 180, 220, 240]
    ])

total_sales_product= np.sum(sales, axis=1)
print("Total sales for Product", total_sales_product)
total_sales_month= np.sum(sales, axis=0)
print("total slaes for months:", total_sales_month)

highest_sales_product= np.argmax(total_sales_product)
print("Highest Sales of product", highest_sales_product+1)
highes_sales_month= np.argmin(total_sales_month)
print("Highes sales of months:", highes_sales_month+1)


below_sales= sales.copy()
below_sales[ below_sales < 100]=0

print(sales)
print(below_sales)
