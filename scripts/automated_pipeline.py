#!/usr/bin/env python3
"""
RFM Segmentation Automated Pipeline
Runs monthly to update customer segments
"""

import pandas as pd
import numpy as np
from datetime import datetime
import pickle
import sys
import os

def load_transaction_data(data_path):
    """Load raw transaction data"""
    print(f"Loading transaction data from {data_path}...")
    df = pd.read_csv(data_path)
    print(f"✓ Loaded {len(df):,} transactions")
    return df

def calculate_rfm(transactions):
    """Calculate RFM metrics from transactions"""
    print("\nCalculating RFM metrics...")
    
    # Assume transactions have: Customer_ID, Date, Amount
    transactions['Date'] = pd.to_datetime(transactions['Date'])
    current_date = transactions['Date'].max() + pd.Timedelta(days=1)
    
    rfm = transactions.groupby('Customer_ID').agg({
        'Date': lambda x: (current_date - x.max()).days,  # Recency
        'Customer_ID': 'count',  # Frequency
        'Amount': 'sum'  # Monetary
    })
    
    rfm.columns = ['Recency', 'Frequency', 'Monetary']
    rfm = rfm.reset_index()
    
    print(f"✓ Calculated RFM for {len(rfm):,} customers")
    return rfm

def assign_clusters(rfm_data, model_path):
    """Assign customers to clusters using trained model"""
    print("\nAssigning customers to clusters...")
    
    sys.path.append('../scripts')
    from score_customers import score_customers
    
    scored = score_customers(rfm_data, model_path)
    print(f"✓ Assigned {len(scored):,} customers to clusters")
    
    return scored

def generate_reports(scored_customers, output_dir):
    """Generate summary reports"""
    print("\nGenerating reports...")
    
    # Cluster summary
    summary = scored_customers.groupby(['Cluster', 'Persona']).agg({
        'Customer_ID': 'count',
        'Monetary': 'sum'
    }).reset_index()
    summary.columns = ['Cluster', 'Persona', 'Customer_Count', 'Total_Revenue']
    
    # Save reports
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    scored_customers.to_csv(
        f'{output_dir}/customer_segments_{timestamp}.csv',
        index=False
    )
    
    summary.to_csv(
        f'{output_dir}/cluster_summary_{timestamp}.csv',
        index=False
    )
    
    print(f"✓ Reports saved with timestamp {timestamp}")
    return summary

def main():
    """Main pipeline execution"""
    print("=" * 70)
    print("RFM SEGMENTATION AUTOMATED PIPELINE")
    print("=" * 70)
    print(f"Execution date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Configuration
    DATA_PATH = '../data/raw/transactions.csv'
    MODEL_PATH = '../models/rfm_clustering_model.pkl'
    OUTPUT_DIR = '../output/automated_runs'
    
    # Create output directory if needed
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    try:
        # Step 1: Load data
        transactions = load_transaction_data(DATA_PATH)
        
        # Step 2: Calculate RFM
        rfm = calculate_rfm(transactions)
        
        # Step 3: Assign clusters
        scored = assign_clusters(rfm, MODEL_PATH)
        
        # Step 4: Generate reports
        summary = generate_reports(scored, OUTPUT_DIR)
        
        print("\n" + "=" * 70)
        print("✓ PIPELINE COMPLETED SUCCESSFULLY")
        print("=" * 70)
        
        print("\nCluster Summary:")
        print(summary)
        
        return 0
        
    except Exception as e:
        print(f"\n✗ Pipeline failed: {str(e)}")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
