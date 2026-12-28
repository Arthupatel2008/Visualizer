import pandas as pd
from sales_analyzer import ExtendedSalesAnalyzer


def print_main_menu():
    print("\n========== Data Analysis & Visualization Program ==========")
    print("Please select an option:")
    print("1. Load Dataset")
    print("2. Explore Data")
    print("3. Perform DataFrame Operations")
    print("4. Handle Missing Data")
    print("5. Generate Descriptive Statistics")
    print("6. Data Visualization")
    print("7. Save Visualization")
    print("8. Exit")
    print("=" * 59)


def handle_explore(analyzer):
    print("\n== Explore Data ==")
    print("1. Display the first 5 rows")
    print("2. Display the last 5 rows")
    print("3. Display column names")
    print("4. Display data types")
    print("5. Display basic info")
    print("6. Display summary table (describe)")
    choice = input("Enter your choice: ").strip()
    analyzer.explore_data(choice)


def handle_dataframe_operations(analyzer):
    if not analyzer._has_data():
        return
    print("\n== DataFrame & NumPy Operations ==")
    print("1. NumPy Array Conversion, Indexing & Slicing")
    print("2. Mathematical Operations & Transform")
    print("3. Combine Datasets (Concat / Merge / Join)")
    print("4. Split Dataset by Column")
    print("5. Search, Sort & Filter Data")
    print("6. Aggregate Functions & GroupBy")
    print("7. Create Pivot Table & Re-index")
    print("8. Generate Summary & Export Results")
    print("9. Back to Main Menu")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        analyzer.numpy_operations()
    elif choice == "2":
        analyzer.mathematical_operations()
    elif choice == "3":
        print("\nCombine Method: 1. Concat  2. Merge (with Region Targets)  3. Join")
        method_choice = input("Choose method: ").strip()
        if method_choice == "1":
            other_path = input("Enter second CSV path (default: data/extra_sales_data.csv): ").strip()
            other_path = other_path or "data/extra_sales_data.csv"
            try:
                other_df = pd.read_csv(other_path)
                analyzer.combine_data(other_df, method="concat")
            except Exception as err:
                print(f"Error reading second dataset: {err}")
        elif method_choice == "2":
            targets = pd.DataFrame({
                "Region": ["North", "South", "East", "West", "Central"],
                "Annual_Target": [55000, 50000, 20000, 52000, 18000],
                "Manager": ["R. Sharma", "A. Nair", "S. Das", "P. Mehta", "K. Verma"],
            })
            analyzer.combine_data(targets, method="merge", on="Region")
        elif method_choice == "3":
            targets = pd.DataFrame({
                "Region": ["North", "South", "East", "West", "Central"],
                "Zone_Code": ["NZ", "SZ", "EZ", "WZ", "CZ"],
            })
            analyzer.combine_data(targets, method="join", on="Region")
        else:
            print("Invalid combine option.")
    elif choice == "4":
        col = input("Enter column to split by (default: Region): ").strip() or "Region"
        analyzer.split_data(col)
    elif choice == "5":
        print("\n1. Search  2. Sort  3. Filter")
        sub = input("Choose operation: ").strip()
        if sub == "1":
            val = input("Enter search keyword (product, region, or sales figure): ").strip()
            analyzer.search_sort_filter(mode="search", value=val)
        elif sub == "2":
            col = input("Enter column to sort by (default: Sales): ").strip() or "Sales"
            order = input("Order (asc/desc, default: desc): ").strip().lower()
            analyzer.search_sort_filter(mode="sort", column=col, ascending=(order == "asc"))
        elif sub == "3":
            col = input("Enter column to filter (e.g., Region, Year, Sales): ").strip() or "Region"
            filter_type = input("Filter type (value/range, default: value): ").strip().lower()
            if filter_type == "range":
                low_raw = input("Minimum value (blank for none): ").strip()
                high_raw = input("Maximum value (blank for none): ").strip()
                try:
                    low_val = float(low_raw) if low_raw else None
                    high_val = float(high_raw) if high_raw else None
                except ValueError:
                    print("Invalid numeric range.")
                    return
                analyzer.search_sort_filter(mode="filter", column=col, min_val=low_val, max_val=high_val)
            else:
                val = input("Enter exact value to match: ").strip()
                analyzer.search_sort_filter(mode="filter", column=col, value=val)
        else:
            print("Invalid operation.")
    elif choice == "6":
        col = input("Enter column to group by (default: Region): ").strip() or "Region"
        analyzer.aggregate_functions(group_by=col)
    elif choice == "7":
        idx = input("Enter index column (default: Region): ").strip() or "Region"
        cols = input("Enter columns field (default: Category): ").strip() or "Category"
        vals = input("Enter values column (default: Sales): ").strip() or "Sales"
        agg = input("Enter aggregation (sum/mean/count, default: sum): ").strip() or "sum"
        analyzer.create_pivot_table(index=idx, columns=cols, values=vals, aggfunc=agg)
    elif choice == "8":
        analyzer.export_results()
    elif choice == "9":
        return
    else:
        print("Invalid choice.")


def handle_missing_data(analyzer):
    print("\n== Handle Missing Data ==")
    print("1. Display rows with missing values")
    print("2. Fill missing values with mean")
    print("3. Drop rows with missing values")
    print("4. Replace missing values with a specific value")
    print("5. Remove duplicate rows")
    print("6. Convert column data types")
    choice = input("Enter your choice: ").strip()
    if choice == "4":
        val = input("Enter replacement value: ").strip()
        analyzer.clean_data(choice, fill_value=val)
    else:
        analyzer.clean_data(choice)


def handle_visualization(analyzer):
    if not analyzer._has_data():
        return
    print("\n== Data Visualization ==")
    print("1. Bar Plot")
    print("2. Line Plot")
    print("3. Scatter Plot")
    print("4. Pie Chart")
    print("5. Histogram")
    print("6. Stack Plot")
    print("7. Subplots Dashboard (2x2)")
    print("8. Heatmap (Seaborn)")
    print("9. Box Plot (Seaborn)")
    print("10. Back to Main Menu")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        print("\n== Bar Plot ==")
        x = input("Enter category column (default: Region): ").strip() or None
        y = input("Enter numeric column (default: Sales): ").strip() or None
        print("Generating bar plot...")
        analyzer.visualize_data("bar", x_col=x, y_col=y)
    elif choice == "2":
        print("\n== Line Plot ==")
        x = input("Enter x-axis column (blank for monthly trend): ").strip() or None
        y = input("Enter y-axis column (blank for Sales & Profit): ").strip() or None
        print("Generating line plot...")
        analyzer.visualize_data("line", x_col=x, y_col=y)
    elif choice == "3":
        print("\n== Scatter Plot ==")
        x = input("Enter x-axis column name (default: Sales): ").strip() or None
        y = input("Enter y-axis column name (default: Profit): ").strip() or None
        hue = input("Enter color grouping column (default: Region): ").strip() or None
        print("Generating scatter plot...")
        analyzer.visualize_data("scatter", x_col=x, y_col=y, hue_col=hue)
    elif choice == "4":
        print("\n== Pie Chart ==")
        x = input("Enter category column (default: Category): ").strip() or None
        y = input("Enter values column (default: Sales): ").strip() or None
        print("Generating pie chart...")
        analyzer.visualize_data("pie", x_col=x, y_col=y)
    elif choice == "5":
        print("\n== Histogram ==")
        x = input("Enter numeric column (default: Sales): ").strip() or None
        print("Generating histogram...")
        analyzer.visualize_data("hist", x_col=x)
    elif choice == "6":
        print("\n== Stack Plot ==")
        x = input("Enter x-axis column (default: Year): ").strip() or None
        hue = input("Enter stack category column (default: Region): ").strip() or None
        y = input("Enter values column (default: Sales): ").strip() or None
        print("Generating stack plot...")
        analyzer.visualize_data("stack", x_col=x, y_col=y, hue_col=hue)
    elif choice == "7":
        print("\n== Subplots Dashboard ==")
        print("Generating subplots dashboard...")
        analyzer.visualize_data("subplots")
    elif choice == "8":
        print("\n== Heatmap (Seaborn) ==")
        print("Generating correlation heatmap...")
        analyzer.visualize_data("heatmap")
    elif choice == "9":
        print("\n== Box Plot (Seaborn) ==")
        x = input("Enter category column (default: Region): ").strip() or None
        y = input("Enter numeric column (default: Sales): ").strip() or None
        print("Generating box plot...")
        analyzer.visualize_data("box", x_col=x, y_col=y)
    elif choice == "10":
        return
    else:
        print("Invalid visualization choice.")


def main():
    analyzer = ExtendedSalesAnalyzer()
    while True:
        print_main_menu()
        try:
            choice = input("Enter your choice: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting the program. Goodbye!")
            break

        if choice == "1":
            print("\n== Load Dataset ==")
            path = input("Enter the path of the dataset (CSV file): ").strip()
            analyzer.load_data(path)
        elif choice == "2":
            handle_explore(analyzer)
        elif choice == "3":
            handle_dataframe_operations(analyzer)
        elif choice == "4":
            handle_missing_data(analyzer)
        elif choice == "5":
            print("\n== Descriptive Statistics ==")
            analyzer.statistical_analysis()
        elif choice == "6":
            handle_visualization(analyzer)
        elif choice == "7":
            print("\n== Save Visualization ==")
            filename = input("Enter file name to save the plot (e.g., scatter_plot.png): ").strip()
            analyzer.save_visualization(filename)
        elif choice == "8":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
