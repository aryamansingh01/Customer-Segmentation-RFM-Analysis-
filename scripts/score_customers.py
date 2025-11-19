#!/usr/bin/env python3
"""
RFM Customer Scoring Script
Assigns new customers to existing RFM clusters based on their behavior
"""

import pandas as pd
import numpy as np
import pickle
from scipy.spatial.distance import euclidean
from datetime import datetime

def load_model(model_path='../models/rfm_clustering_model.pkl'):
    """Load the trained clustering model"""
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    return model

def normalize_features(customer_data, normalization_params):
    """
    Normalize customer RFM features using training set parameters
    
    Args:
        customer_ DataFrame with Recency, Frequency, Monetary columns
        normalization_params: Dict with mean and std for each feature
    
    Returns:
        DataFrame with normalized features
    """
    normalized = customer_data.copy()
    
    for feature in ['Recency', 'Frequency', 'Monetary']:
        mean = normalization_params[f'{feature}_mean']
        std = normalization_params[f'{feature}_std']
        normalized[f'{feature}_Normalized'] = (customer_data[feature] - mean) / std
    
    return normalized

def assign_cluster(customer_features, cluster_centroids):
    """
    Assign customer to nearest cluster based on Euclidean distance
    
    Args:
        customer_features: Dict with Recency, Frequency, Monetary values
        cluster_centroids: Dict of cluster centroids
    
    Returns:
        Assigned cluster ID
    """
    customer_vector = np.array([
        customer_features['Recency'],
        customer_features['Frequency'],
        customer_features['Monetary']
    ])
    
    min_distance = float('inf')
    assigned_cluster = None
    
    for cluster_id, centroid in cluster_centroids.items():
        centroid_vector = np.array([
            centroid['Recency'],
            centroid['Frequency'],
            centroid['Monetary']
        ])
        
        distance = euclidean(customer_vector, centroid_vector)
        
        if distance < min_distance:
            min_distance = distance
            assigned_cluster = cluster_id
    
    return assigned_cluster, min_distance

def score_customers(customer_data, model_path='../models/rfm_clustering_model.pkl'):
    """
    Score new customers and assign them to clusters
    
    Args:
        customer_ DataFrame with Customer_ID, Recency, Frequency, Monetary
        model_path: Path to trained model file
    
    Returns:
        DataFrame with cluster assignments and personas
    """
    # Load model
    model = load_model(model_path)
    
    # Normalize features
    normalized_data = normalize_features(
        customer_data, 
        model['normalization_params']
    )
    
    # Assign clusters
    results = []
    for idx, row in customer_data.iterrows():
        cluster_id, distance = assign_cluster(
            {
                'Recency': row['Recency'],
                'Frequency': row['Frequency'],
                'Monetary': row['Monetary']
            },
            model['cluster_centroids']
        )
        
        results.append({
            'Customer_ID': row['Customer_ID'],
            'Recency': row['Recency'],
            'Frequency': row['Frequency'],
            'Monetary': row['Monetary'],
            'Cluster': cluster_id,
            'Persona': model['cluster_personas'][cluster_id],
            'Distance_to_Centroid': distance,
            'Assignment_Date': datetime.now().strftime('%Y-%m-%d')
        })
    
    return pd.DataFrame(results)

# Example usage
if __name__ == "__main__":
    # Example: Score new customers
    new_customers = pd.DataFrame({
        'Customer_ID': [999001, 999002, 999003],
        'Recency': [15, 200, 350],
        'Frequency': [25, 5, 1],
        'Monetary': [3500, 500, 50]
    })
    
    print("Scoring new customers...")
    scored_customers = score_customers(new_customers)
    
    print("\nResults:")
    print(scored_customers)
    
    # Save results
    scored_customers.to_csv('../output/New_Customer_Scores.csv', index=False)
    print("\n✓ Saved: New_Customer_Scores.csv")
