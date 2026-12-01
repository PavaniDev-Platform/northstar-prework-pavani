from pathlib import Path
def calculate_total(weekly_sales: dict) -> float:
    if not isinstance(weekly_sales,dict):
        raise TypeError("weekly_sales must be a dictionary")
    
    total_revenue=0
    for revenue in weekly_sales.values():
        total_revenue+=revenue
    return total_revenue

def calculate_average(weekly_sales: dict)->float:
    if (not isinstance(weekly_sales,dict)):
       raise TypeError("weekly_sales must be a dictionary")
    
    total_revenue=calculate_total(weekly_sales)
    number_of_sales=len(weekly_sales)
    average_sales=total_revenue/number_of_sales
    return average_sales

def classify_region(week_sale,avg_sales):
    if not isinstance(week_sale,(int,float)) or not isinstance(avg_sales,(int,float)):
       raise TypeError("week_sale,avg_sales must be a number")
    if (week_sale >= avg_sales) :
       return "Above average"
    else:
        return "Below average"
    
def main():
    weekly_sales = {
        "North":   14200,
        "South":    9100,
        "East":    16700,
        "West":    10800,
        "Central": 12400,
    }
    #Resolve current python script file path to generate report in same folder
    resolve_python_filepath = Path(__file__).parent
    report_path = resolve_python_filepath / "region_summary_report.txt"
    avg_sales=calculate_average(weekly_sales)
    total_revenue=calculate_total(weekly_sales)
    #Code to get maximum region name based on maximum sales
    max_region = max(weekly_sales, key=weekly_sales.get)
    max_sales = weekly_sales[max_region]
    #Code to get minimum region name based on maximum sales
    min_region = min(weekly_sales, key=weekly_sales.get)
    min_sales = weekly_sales[min_region]
    #Used to hold region name,sale and classification to avoid redundant loops
    sale_details=""
    print("----------------------------------")
    print("Regional Weekly Sales Report")
    print("----------------------------------")
    
    for region,sale in weekly_sales.items():
        classification=""
        classification=classify_region(sale,avg_sales)
        sale_details+=f"{region},{sale},{classification}\n" 
    print(f"{sale_details}")

    print("----------------------------------")
    print("Regional Weekly Sales Summary.")
    print("----------------------------------")
    print(f"Total Sales:{total_revenue:,}")
    print(f"Average Sales:{avg_sales:,}")
    print(f"Maximum Sales:Region:{max_region},Sales:{max_sales}")
    print(f"Minimum Sales:Region:{min_region},Sales:{min_sales}")
    
    
    with open(report_path,"w") as f:
        f.write("Regional Weekly Sales Report\n")
        f.write("-------------------------------\n")
        f.write(sale_details)
        f.write("-------------------------------\n")
        f.write("Regional Weekly Sales Summary.\n")
        f.write("-------------------------------\n")
        f.write(f"Total Sales:{total_revenue:,}\n")
        f.write(f"Average Sales:{avg_sales:,}\n")
        f.write(f"Maximum Sales:Region:{max_region},Sales:{max_sales}\n")
        f.write(f"Minimum Sales:Region:{min_region},Sales:{min_sales}\n")
       

if __name__=="__main__":
    main()