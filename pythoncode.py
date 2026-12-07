
stores = {
    101: {
        "Product Name": "Laptop",
        "Category": "Electronics",
        "Price": 50000,
        "Stock": 10
    },
    102: {
        "Product Name": "Mouse",
        "Category": "Electronics",
        "Price": 500,
        "Stock": 20
    },
    103: {
        "Product Name": "Keyboard",
        "Category": "Electronics",
        "Price": 1200,
        "Stock": 15
    },
    104: {
        "Product Name": "Chair",
        "Category": "Furniture",
        "Price": 3000,
        "Stock": 8
    },
    105: {
        "Product Name": "Table",
        "Category": "Furniture",
        "Price": 5000,
        "Stock": 5
    }
}


def store():
    print("Welcome to the Store!")
    name = input("May I know your name please? ")
    id = input(f"Hello, {name}! may i know your ID please? ")

    print(f"Thank you, {name} (ID: {id}). How can I assist you today?")
    print("The proderct avalabel in stor are : ")

    for k, v in stores.items():
        print(f"Product ID: {k}, Product Name: {v['Product Name']}")

    num = int(input("enter how may item u want to buy : "))

    lis = []
    lis2 = []
    pri = []

    for i in range(1, num + 1):

        id2 = int(input("Enter the ID of the prodect u want to buy : "))

        if id2 in stores:
            print("The prodect of this id is present ")

            qont = int(input("How mnay portion of it do u want : "))

            if qont > 0 and qont <= stores[id2]['Stock']:

                print("The stocke is present sir/madam ")

                lis.append(id2)
                lis2.append(qont)
                pri.append(stores[id2]['Price'])
                print(f"Product: {i} ")
                print(f"Product ID:{id2}")
                print(f"Prodect Name : {stores[id2]['Product Name']} ")
                print(f"Quantity:{qont}")
            else:
                print(
                    "Sir/madam we will update the stocke soon, u can buy it after some time sir/madam ")

                print(f"Prodect Name : {stores[id2]['Product Name']} ")
                print(f"Available Stock  : {stores[id2]['Stock']} ")
                print(f"Required Quantity:{qont}")
                print("Error: Insufficient stock! ")
                print("Order Status: Failed")

                return

        else:
            print("the id u had writen it is not there in stock sir ")
            return

    print("-" * 50)
    print("========= CUSTOMER BILL ==========")
    print(f"Customer ID: {id}")
    print(f"Customer Name: {name}")
    print("Product Details:")

    total = 0

    for i in range(len(lis)):

        print(f"Product Name: {stores[lis[i]]['Product Name']}")
        print(f"Price: {stores[lis[i]]['Price']}")
        print(f"Quantity: {lis2[i]}")

        amount = stores[lis[i]]['Price'] * lis2[i]

        print(f"Amount: {amount}")
        # print("-" * 50)

        total += amount

    print("-" * 50)
    print(f"total Products: {sum(lis2)}")

    print(f"Total Amount: {total}₹")

    if total >= 10000:
        dis = 15
    elif total >= 5000:
        dis = 10
    elif total >= 1000:
        dis = 5
    else:
        dis = 0

    if dis > 0:
        print(f"You got {dis}% of discount")
        discount = total * dis / 100
        print(f"Discount={discount}")
    else:
        print("You did't get any discount")
        discount = 0
    after_dis = total - discount

    print(f"After discount yout total amount is {after_dis}")

    gst = after_dis * 0.18

    print(f"The 18% of GST : {gst}")

    print(f"Your final amount is : {after_dis + gst}")

    print("-" * 50)

    if lis:
        max_product = max(lis, key=lambda x: stores[x]["Price"])
        print(
            f"Most Expensive Product : {stores[max_product]['Product Name']} ")

        min_product = min(lis, key=lambda x: stores[x]["Price"])
        print(f"Cheapest Product : {stores[min_product]['Product Name']} ")

    unique_categories = set(stores[lis[i]]['Category']for i in range(len(lis)))

    print(f"Unique Categories : {unique_categories}")


store()
