# SIMPLE REPORTING SCRIPT - ALIGNS WITH ETL OUTPUT
import pandas as pd
import numpy as np
import os
from datetime import datetime

class SimplePerfumeReporter:
    def __init__(self):
        self.data = None
        self.reports = {}
    
    def load_latest_data(self):
        """Load the most recent ETL output file"""
        print("Loading latest ETL data...")
        
        try:
            # Find the perfume_etl_results folder on desktop
            results_dir = os.path.join(os.path.expanduser("~"), "Desktop", "perfume_etl_results")
            
            if not os.path.exists(results_dir):
                print("❌ No ETL results folder found. Run the ETL script first.")
                return False
            
            # Find all CSV files in the directory
            csv_files = [f for f in os.listdir(results_dir) if f.endswith('.csv') and f.startswith('perfume_data_')]
            
            if not csv_files:
                print("❌ No perfume data files found.")
                return False
            
            # Get the most recent file
            latest_file = sorted(csv_files)[-1]
            file_path = os.path.join(results_dir, latest_file)
            
            self.data = pd.read_csv(file_path)
            print(f"✓ Loaded data from: {latest_file}")
            print(f"✓ Records loaded: {len(self.data):,}")
            return True
            
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            return False
    
    def generate_executive_summary(self):
        """Generate executive summary report"""
        print("\n" + "="*60)
        print("EXECUTIVE SUMMARY REPORT")
        print("="*60)
        
        # Basic metrics
        total_products = len(self.data)
        unique_brands = self.data['brand'].nunique()
        total_revenue = self.data['revenue'].sum()
        total_inventory_value = self.data['inventory_value'].sum()
        avg_price = self.data['price'].mean()
        
        print(f"📊 Total Products: {total_products:,}")
        print(f"🏷️  Unique Brands: {unique_brands}")
        print(f"💰 Average Price: ${avg_price:.2f}")
        print(f"💵 Total Revenue: ${total_revenue:,.2f}")
        print(f"📦 Inventory Value: ${total_inventory_value:,.2f}")
        
        # Store for later use
        self.reports['executive'] = {
            'total_products': total_products,
            'unique_brands': unique_brands,
            'total_revenue': total_revenue,
            'inventory_value': total_inventory_value,
            'avg_price': avg_price
        }
    
    def generate_brand_analysis(self):
        """Generate brand performance analysis"""
        print("\n" + "="*60)
        print("BRAND PERFORMANCE ANALYSIS")
        print("="*60)
        
        # Brand performance summary
        brand_stats = self.data.groupby('brand').agg({
            'id': 'count',
            'price': ['mean', 'min', 'max'],
            'revenue': 'sum',
            'available': 'sum',
            'sold': 'sum'
        }).round(2)
        
        # Flatten column names
        brand_stats.columns = ['product_count', 'avg_price', 'min_price', 'max_price', 'total_revenue', 'total_available', 'total_sold']
        
        # Calculate additional metrics
        brand_stats['sell_through_rate'] = (brand_stats['total_sold'] / (brand_stats['total_available'] + brand_stats['total_sold']) * 100).round(1)
        
        # Sort by revenue
        brand_stats = brand_stats.sort_values('total_revenue', ascending=False)
        
        print("Top Performing Brands:")
        print("-" * 50)
        for brand, row in brand_stats.head(10).iterrows():
            print(f"🏆 {brand}")
            print(f"   Products: {row['product_count']:>2} | "
                  f"Avg Price: ${row['avg_price']:>6.2f} | "
                  f"Revenue: ${row['total_revenue']:>8.2f}")
            print(f"   Available: {row['total_available']:>3} | "
                  f"Sold: {row['total_sold']:>3} | "
                  f"Sell-through: {row['sell_through_rate']:>5.1f}%")
            print()
        
        self.reports['brand_analysis'] = brand_stats
    
    def generate_price_analysis(self):
        """Generate price segment analysis"""
        print("\n" + "="*60)
        print("PRICE SEGMENT ANALYSIS")
        print("="*60)
        
        if 'price_segment' not in self.data.columns:
            print("No price segment data available")
            return
        
        price_analysis = self.data.groupby('price_segment').agg({
            'id': 'count',
            'price': ['mean', 'min', 'max'],
            'revenue': 'sum',
            'available': 'sum'
        }).round(2)
        
        price_analysis.columns = ['product_count', 'avg_price', 'min_price', 'max_price', 'total_revenue', 'total_available']
        
        total_products = len(self.data)
        
        print("Price Segment Performance:")
        print("-" * 40)
        for segment, row in price_analysis.iterrows():
            percentage = (row['product_count'] / total_products) * 100
            print(f"💰 {segment}")
            print(f"   Products: {row['product_count']:>3} ({percentage:>5.1f}%) | "
                  f"Avg Price: ${row['avg_price']:>6.2f}")
            print(f"   Revenue: ${row['total_revenue']:>9.2f} | "
                  f"Available: {row['total_available']:>3} units")
            print()
        
        self.reports['price_analysis'] = price_analysis
    
    def generate_inventory_analysis(self):
        """Generate inventory status report"""
        print("\n" + "="*60)
        print("INVENTORY ANALYSIS")
        print("="*60)
        
        # Inventory status
        total_available = self.data['available'].sum()
        total_sold = self.data['sold'].sum()
        total_inventory = total_available + total_sold
        
        # Stock status categories
        out_of_stock = len(self.data[self.data['available'] == 0])
        low_stock = len(self.data[(self.data['available'] > 0) & (self.data['available'] <= 10)])
        in_stock = len(self.data[self.data['available'] > 10])
        
        sell_through_rate = (total_sold / total_inventory * 100) if total_inventory > 0 else 0
        
        print("Inventory Overview:")
        print("-" * 30)
        print(f"📦 Total Available: {total_available:,} units")
        print(f"🛒 Total Sold: {total_sold:,} units")
        print(f"📊 Sell-through Rate: {sell_through_rate:.1f}%")
        
        print("\nStock Status:")
        print("-" * 30)
        print(f"✅ In Stock (>10 units): {in_stock} products")
        print(f"⚠️  Low Stock (1-10 units): {low_stock} products")
        print(f"❌ Out of Stock: {out_of_stock} products")
        
        self.reports['inventory'] = {
            'total_available': total_available,
            'total_sold': total_sold,
            'sell_through_rate': sell_through_rate,
            'in_stock': in_stock,
            'low_stock': low_stock,
            'out_of_stock': out_of_stock
        }
    
    def generate_product_type_analysis(self):
        """Generate product type analysis"""
        print("\n" + "="*60)
        print("PRODUCT TYPE ANALYSIS")
        print("="*60)
        
        if 'type' not in self.data.columns:
            print("No product type data available")
            return
        
        type_analysis = self.data['type'].value_counts()
        total_products = len(self.data)
        
        print("Product Type Distribution:")
        print("-" * 35)
        for product_type, count in type_analysis.items():
            percentage = (count / total_products) * 100
            avg_price = self.data[self.data['type'] == product_type]['price'].mean()
            print(f"🧴 {product_type:<20} {count:>3} products ({percentage:>5.1f}%) | "
                  f"Avg: ${avg_price:>6.2f}")
        
        self.reports['product_types'] = type_analysis
    
    def generate_geographic_analysis(self):
        """Generate geographic distribution analysis"""
        print("\n" + "="*60)
        print("GEOGRAPHIC DISTRIBUTION")
        print("="*60)
        
        if 'state' not in self.data.columns:
            print("No geographic data available")
            return
        
        state_analysis = self.data['state'].value_counts().head(10)
        total_products = len(self.data)
        
        print("Top States by Product Count:")
        print("-" * 35)
        for state, count in state_analysis.items():
            percentage = (count / total_products) * 100
            avg_price = self.data[self.data['state'] == state]['price'].mean()
            total_revenue = self.data[self.data['state'] == state]['revenue'].sum()
            print(f"📍 {state:<15} {count:>3} products ({percentage:>5.1f}%) | "
                  f"Avg: ${avg_price:>6.2f} | Revenue: ${total_revenue:>8.2f}")
        
        self.reports['geographic'] = state_analysis
    
    def save_detailed_reports(self):
        """Save detailed reports to Excel"""
        print("\nSaving detailed reports...")
        
        try:
            # Create reports directory
            reports_dir = os.path.join(os.path.expanduser("~"), "Desktop", "perfume_reports")
            os.makedirs(reports_dir, exist_ok=True)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            excel_file = os.path.join(reports_dir, f"detailed_reports_{timestamp}.xlsx")
            
            with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
                # Main data
                self.data.to_excel(writer, sheet_name='All_Data', index=False)
                
                # Brand analysis
                if 'brand_analysis' in self.reports:
                    self.reports['brand_analysis'].to_excel(writer, sheet_name='Brand_Analysis')
                
                # Price analysis
                if 'price_analysis' in self.reports:
                    self.reports['price_analysis'].to_excel(writer, sheet_name='Price_Analysis')
                
                # Executive summary sheet
                exec_data = []
                for key, value in self.reports.get('executive', {}).items():
                    exec_data.append({'Metric': key.replace('_', ' ').title(), 'Value': value})
                exec_df = pd.DataFrame(exec_data)
                exec_df.to_excel(writer, sheet_name='Executive_Summary', index=False)
            
            print(f"✓ Detailed reports saved to: {excel_file}")
            return True
            
        except Exception as e:
            print(f"❌ Error saving detailed reports: {e}")
            return False
    
    def save_summary_report(self):
        """Save a text summary report"""
        try:
            reports_dir = os.path.join(os.path.expanduser("~"), "Desktop", "perfume_reports")
            os.makedirs(reports_dir, exist_ok=True)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            summary_file = os.path.join(reports_dir, f"summary_report_{timestamp}.txt")
            
            with open(summary_file, 'w') as f:
                f.write("PERFUME DATA - SUMMARY REPORT\n")
                f.write("=" * 50 + "\n")
                f.write(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 50 + "\n\n")
                
                # Executive Summary
                f.write("EXECUTIVE SUMMARY:\n")
                f.write("-" * 30 + "\n")
                exec_data = self.reports.get('executive', {})
                for key, value in exec_data.items():
                    if isinstance(value, float):
                        if 'price' in key:
                            f.write(f"{key.replace('_', ' ').title()}: ${value:,.2f}\n")
                        else:
                            f.write(f"{key.replace('_', ' ').title()}: {value:,.0f}\n")
                    else:
                        f.write(f"{key.replace('_', ' ').title()}: {value}\n")
                
                f.write("\n")
                
                # Top Brands
                f.write("TOP BRANDS BY REVENUE:\n")
                f.write("-" * 30 + "\n")
                if 'brand_analysis' in self.reports:
                    top_brands = self.reports['brand_analysis'].head(5)
                    for brand, row in top_brands.iterrows():
                        f.write(f"{brand}: ${row['total_revenue']:,.2f} ({row['product_count']} products)\n")
            
            print(f"✓ Summary report saved to: {summary_file}")
            return True
            
        except Exception as e:
            print(f"❌ Error saving summary report: {e}")
            return False
    
    def run_complete_reporting(self):
        """Run complete reporting suite"""
        print("SIMPLE PERFUME REPORTING SYSTEM")
        print("=" * 50)
        
        # Load data
        if not self.load_latest_data():
            return False
        
        # Generate all reports
        self.generate_executive_summary()
        self.generate_brand_analysis()
        self.generate_price_analysis()
        self.generate_inventory_analysis()
        self.generate_product_type_analysis()
        self.generate_geographic_analysis()
        
        # Save reports
        self.save_detailed_reports()
        self.save_summary_report()
        
        print("\n" + "="*50)
        print("REPORTING COMPLETED SUCCESSFULLY!")
        print("="*50)
        print("Check your Desktop for 'perfume_reports' folder")
        return True

# Quick analysis function
def quick_analysis():
    """Quick analysis without the full class"""
    try:
        # Find and load latest data
        results_dir = os.path.join(os.path.expanduser("~"), "Desktop", "perfume_etl_results")
        csv_files = [f for f in os.listdir(results_dir) if f.endswith('.csv') and f.startswith('perfume_data_')]
        
        if not csv_files:
            print("No ETL data found. Run simple_etl.py first.")
            return
        
        latest_file = sorted(csv_files)[-1]
        file_path = os.path.join(results_dir, latest_file)
        data = pd.read_csv(file_path)
        
        print("\n🔍 QUICK ANALYSIS")
        print("=" * 30)
        print(f"Records: {len(data):,}")
        print(f"Brands: {data['brand'].nunique()}")
        print(f"Avg Price: ${data['price'].mean():.2f}")
        print(f"Total Revenue: ${data['revenue'].sum():.2f}")
        
        # Top brand
        top_brand = data.groupby('brand')['revenue'].sum().idxmax()
        top_revenue = data.groupby('brand')['revenue'].sum().max()
        print(f"Top Brand: {top_brand} (${top_revenue:.2f})")
        
    except Exception as e:
        print(f"Quick analysis error: {e}")

# Main execution
if __name__ == "__main__":
    print("SIMPLE PERFUME REPORTING SCRIPT")
    print("Aligns with ETL Output")
    print("=" * 50)
    
    # Run quick analysis first
    quick_analysis()
    
    print("\n" + "="*50)
    print("RUNNING COMPLETE REPORTING...")
    print("="*50)
    
    # Run complete reporting
    reporter = SimplePerfumeReporter()
    success = reporter.run_complete_reporting()
    
    if success:
        print("\n🎉 All reports generated successfully!")
    else:
        print("\n❌ Reporting failed. Check errors above.")