import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import warnings
warnings.filterwarnings("ignore")

try:
    get_ipython().run_line_magic('matplotlib', 'inline')
except:
    pass

class DataVisualizationTool:
    def __init__(self, data_path):
        self.df = pd.read_csv(data_path) if data_path.endswith('.csv') else pd.read_excel(data_path)
        self.col_map = {col.lower(): col for col in self.df.columns}
        self.columns = self.df.columns.tolist()
        self.numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        self.categorical_cols = self.df.select_dtypes(include=['object', 'category']).columns.tolist()

    def _get_column(self, col_name):
        return self.col_map.get(col_name.lower())

    def show_head(self, n=5):
        return self.df.head(n)

    def plot_scatter(self, x_col, y_col, interactive=False):
        x_col_actual = self._get_column(x_col)
        y_col_actual = self._get_column(y_col)
        if not x_col_actual or not y_col_actual:
            print("One or both columns not found.")
            return

        # Both must be numeric
        if x_col_actual not in self.numeric_cols or y_col_actual not in self.numeric_cols:
            print(f"Scatter plot requires both x and y columns to be numeric.\nNumeric columns: {self.numeric_cols}")
            return

        if interactive:
            fig = px.scatter(self.df, x=x_col_actual, y=y_col_actual, title=f'Scatter Plot: {x_col_actual} vs {y_col_actual}')
            fig.show()
        else:
            plt.figure(figsize=(8, 6))
            plt.scatter(self.df[x_col_actual], self.df[y_col_actual])
            plt.xlabel(x_col_actual)
            plt.ylabel(y_col_actual)
            plt.title(f'Scatter Plot: {x_col_actual} vs {y_col_actual}')
            plt.show()

    def plot_line(self, x_col, y_col, interactive=False):
        x_col_actual = self._get_column(x_col)
        y_col_actual = self._get_column(y_col)
        if not x_col_actual or not y_col_actual:
            print("One or both columns not found.")
            return

        # Y must be numeric, X can be numeric or categorical
        if y_col_actual not in self.numeric_cols:
            print(f"Line plot requires the y-axis column to be numeric.\nNumeric columns: {self.numeric_cols}")
            return

        if interactive:
            fig = px.line(self.df, x=x_col_actual, y=y_col_actual, title=f'Line Plot: {x_col_actual} vs {y_col_actual}')
            fig.show()
        else:
            plt.figure(figsize=(8, 6))
            plt.plot(self.df[x_col_actual], self.df[y_col_actual])
            plt.xlabel(x_col_actual)
            plt.ylabel(y_col_actual)
            plt.title(f'Line Plot: {x_col_actual} vs {y_col_actual}')
            plt.show()

    def plot_bar(self, x_col, y_col, interactive=False):
        x_col_actual = self._get_column(x_col)
        y_col_actual = self._get_column(y_col)
        if not x_col_actual or not y_col_actual:
            print("One or both columns not found.")
            return

        # Only y_col must be numeric; x_col can be any type (categorical or numeric)
        if y_col_actual not in self.numeric_cols:
            print(f"Bar plot requires y-axis column to be numeric.\nNumeric columns: {self.numeric_cols}")
            return

        if interactive:
            fig = px.bar(self.df, x=x_col_actual, y=y_col_actual, title=f'Bar Plot: {x_col_actual} vs {y_col_actual}')
            fig.show()
        else:
            plt.figure(figsize=(8, 6))
            plt.bar(self.df[x_col_actual], self.df[y_col_actual])
            plt.xlabel(x_col_actual)
            plt.ylabel(y_col_actual)
            plt.title(f'Bar Plot: {x_col_actual} vs {y_col_actual}')
            plt.show()

    def plot_histogram(self, col, interactive=False):
        col_actual = self._get_column(col)
        if not col_actual:
            print("Column not found.")
            return

        # Must be numeric
        if col_actual not in self.numeric_cols:
            print(f"Histogram requires a numeric column.\nNumeric columns: {self.numeric_cols}")
            return

        if interactive:
            fig = px.histogram(self.df, x=col_actual, title=f'Histogram: {col_actual}')
            fig.show()
        else:
            plt.figure(figsize=(8, 6))
            plt.hist(self.df[col_actual], bins=20)
            plt.xlabel(col_actual)
            plt.ylabel('Frequency')
            plt.title(f'Histogram: {col_actual}')
            plt.show()

    def plot_box(self, col, interactive=False):
        col_actual = self._get_column(col)
        if not col_actual:
            print("Column not found.")
            return

        # Must be numeric
        if col_actual not in self.numeric_cols:
            print(f"Box plot requires a numeric column.\nNumeric columns: {self.numeric_cols}")
            return

        if interactive:
            fig = px.box(self.df, y=col_actual, title=f'Box Plot: {col_actual}')
            fig.show()
        else:
            plt.figure(figsize=(8, 6))
            plt.boxplot(self.df[col_actual])
            plt.ylabel(col_actual)
            plt.title(f'Box Plot: {col_actual}')
            plt.show()

    def plot_correlation_matrix(self, interactive=False):
        if not self.numeric_cols:
            print("No numeric columns available for correlation matrix.")
            return

        corr = self.df[self.numeric_cols].corr()
        if interactive:
            fig = px.imshow(corr, text_auto=True, title='Correlation Matrix')
            fig.show()
        else:
            plt.figure(figsize=(10, 8))
            sns.heatmap(corr, annot=True, cmap='coolwarm')
            plt.title('Correlation Matrix')
            plt.show()


# ... other parts unchanged ...

def main():
    data_path = input("Enter the path to your CSV file: ")
    tool = DataVisualizationTool(data_path)
    print("\nData preview:")
    print(tool.show_head())


    while True:
        print("\nAvailable plot types:")
        print("1 - Scatter Plot (requires both x and y numeric columns)")
        print("2 - Line Plot (requires y numeric column; x can be numeric or categorical)")  # updated message here
        print("3 - Bar Plot (requires y to be numeric, x can be categorical or numeric)")
        print("4 - Histogram (requires single numeric column)")
        print("5 - Box Plot (requires single numeric column)")
        print("6 - Correlation Matrix (numeric columns only)")
        print("0 - Exit")


        choice = input("Select a plot type by entering the number: ").strip()


        if choice == '0':
            print("Exiting.")
            break


        interactive_input = input("Interactive plot? (yes/no): ").strip().lower()
        interactive = interactive_input.startswith('y')


        if choice in ['1', '2', '3']:
            print(f"Available columns: {tool.columns}")
            x_col = input("Enter x-axis column: ").strip()
            y_col = input("Enter y-axis column: ").strip()


            if choice == '1':
                tool.plot_scatter(x_col, y_col, interactive)
            elif choice == '2':
                tool.plot_line(x_col, y_col, interactive)
            elif choice == '3':
                tool.plot_bar(x_col, y_col, interactive)


        elif choice == '4':
            print(f"Available numeric columns: {tool.numeric_cols}")
            col = input("Enter column for histogram: ").strip()
            tool.plot_histogram(col, interactive)


        elif choice == '5':
            print(f"Available numeric columns: {tool.numeric_cols}")
            col = input("Enter column for box plot: ").strip()
            tool.plot_box(col, interactive)


        elif choice == '6':
            tool.plot_correlation_matrix(interactive)


        else:
            print("Invalid choice! Please select a valid number from the menu.")

if __name__ == '__main__':
    main()
