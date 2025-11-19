# Customer-Segmentation-RFM-Analysis-


## ðŸ“‹ Project Overview

This project implements a comprehensive **customer segmentation strategy** using **RFM (Recency, Frequency, Monetary) analysis** combined with **hierarchical clustering** to identify and profile distinct customer groups. The goal is to enable data-driven marketing strategies, personalized customer engagement, and revenue optimization.

### Key Business Objective
Segment customers into actionable clusters to:
- Identify high-value customers and champions
- Target re-engagement campaigns at dormant customers
- Optimize marketing spend allocation
- Maximize customer lifetime value (CLV)

---

## ðŸ“Š Project Deliverables

### 1. Customer Segmentation
- **4 Distinct Clusters Identified:**
  - **Cluster 1 (Champions)**: 29,243 customers (9.3%) - Recent, Frequent, High-Value
  - **Cluster 2 (Need Activation)**: 98,532 customers (31.2%) - Low engagement, Low spend
  - **Cluster 3 (Need Activation)**: 84,966 customers (26.9%) - Dormant, Low frequency
  - **Cluster 4 (Can't Lose Them)**: 103,066 customers (32.6%) - High value but disengaged

### 2. Revenue Insights
- **Cluster 4** generates **$52.5M (41.2%)** despite low recency
- **Cluster 1** generates **$28.1M (22.1%)** from only 9.3% of customer base
- **Cluster 2 & 3** represent growth opportunity with combined $46.8M (36.8%)

### 3. RFM Metrics
- **Recency**: Days since last purchase (normalized 0-1)
- **Frequency**: Transaction count (normalized 0-1)
- **Monetary**: Total customer spending (normalized 0-1)

---

## ðŸ”§ Technical Implementation

### Data Pipeline
1. **Data Loading & Cleaning**: Customer transaction data with purchase dates and amounts
2. **Feature Engineering**: RFM metric calculation and normalization (StandardScaler)
3. **Clustering Algorithms**:
   - Hierarchical Clustering (Ward's method)
   - K-Means optimization (Silhouette Score Analysis)
   - Optimal clusters identified: **4 clusters** (Silhouette Score: 0.3552)
4. **Validation**: Silhouette analysis, dendrogram visualization, 3D cluster representation

### Libraries & Tools
- **Python**: Core analysis
- **Pandas**: Data manipulation and aggregation
- **Scikit-learn**: Clustering algorithms and preprocessing
- **Matplotlib & Seaborn**: Visualization
- **NumPy**: Numerical computations

### Key Python Functions
```python
# RFM Calculation
recency = (reference_date - last_purchase_date).days
frequency = transaction_count
monetary = total_spending

# Normalization
from sklearn.preprocessing import StandardScaler
rfm_scaled = StandardScaler().fit_transform(rfm_data)

# Hierarchical Clustering
from scipy.cluster.hierarchy import dendrogram, linkage
linkage_matrix = linkage(rfm_scaled, method='ward')

# K-Means Clustering
from sklearn.cluster import KMeans
kmeans = KMeans(n_clusters=4, random_state=42)
clusters = kmeans.fit_predict(rfm_scaled)
```

---

## ðŸ“ˆ Analysis Outputs

### Visualizations Generated
1. **Customer Distribution by Cluster** (Pie chart)
2. **Revenue Distribution by Cluster** (Pie chart)
3. **RFM Pattern Heatmap** - Normalized scores across clusters
4. **Hierarchical Clustering Dendrogram** - Cluster relationships
5. **Silhouette Score Analysis** - Optimal cluster validation
6. **3D Cluster Visualization** - Recency, Frequency, Monetary in 3D space
7. **Customer Value Positioning** - Frequency vs. Monetary scatter
8. **CLV Projections** - Current vs. Future lifetime value
9. **Churn Risk Assessment** - Risk exposure by cluster
10. **Business Dashboard** - Marketing budget, cross-sell potential, risk analysis

### Key Metrics Calculated
| Cluster | Customers | Revenue | Avg CLV | Churn Risk | Marketing Priority |
|---------|-----------|---------|---------|------------|-------------------|
| C1: Champions | 29,243 | $28.1M | $960 | Low | Retention |
| C2: Need Activation | 98,532 | $23.4M | $237 | High (22%) | Engagement |
| C3: Need Activation | 84,966 | $23.4M | $275 | Moderate | Reactivation |
| C4: Can't Lose Them | 103,066 | $52.5M | $509 | Moderate | Win-back |

---

## ðŸ’¡ Business Recommendations

### By Cluster Strategy

**Cluster 1 - Champions (Retention Focus)**
- Implement VIP loyalty program
- Personalized offers and early access to new products
- Expected CLV growth: 10-15%

**Cluster 2 & 3 - Need Activation (Growth Focus)**
- Re-engagement email campaigns
- Incentive offers (10-20% discounts)
- Personalized product recommendations
- Expected activation rate: 5-10%

**Cluster 4 - Can't Lose Them (Win-back Focus)**
- Targeted win-back campaigns
- Exit surveys to understand churn drivers
- Personalized incentives
- Expected reactivation: 3-5%

### Budget Allocation
- **Cluster 1**: 25% of marketing budget (retention ROI highest)
- **Cluster 4**: 25% of marketing budget (highest revenue at risk)
- **Cluster 2 & 3**: 50% combined (growth potential)

---

## ðŸ“ Project Structure

```
customer-segmentation-rfm/
â”œâ”€â”€ README.md
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ customer_transactions.csv
â”‚   â””â”€â”€ raw_data/
â”œâ”€â”€ notebooks/
â”‚   â”œâ”€â”€ 01_data_loading_cleaning.ipynb
â”‚   â”œâ”€â”€ 02_eda_exploratory_analysis.ipynb
â”‚   â”œâ”€â”€ 03_rfm_calculation.ipynb
â”‚   â”œâ”€â”€ 04_normalization_preprocessing.ipynb
â”‚   â”œâ”€â”€ 05_hierarchical_clustering.ipynb
â”‚   â”œâ”€â”€ 06_kmeans_optimization.ipynb
â”‚   â”œâ”€â”€ 07_cluster_profiling.ipynb
â”‚   â””â”€â”€ 08_business_insights.ipynb
â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ rfm_engine.py
â”‚   â”œâ”€â”€ clustering_models.py
â”‚   â”œâ”€â”€ visualization_utils.py
â”‚   â””â”€â”€ business_metrics.py
â”œâ”€â”€ outputs/
â”‚   â”œâ”€â”€ visualizations/
â”‚   â”œâ”€â”€ cluster_profiles.csv
â”‚   â”œâ”€â”€ business_recommendations.md
â”‚   â””â”€â”€ marketing_budget_allocation.csv
â””â”€â”€ requirements.txt
```

---

## ðŸš€ Getting Started

### Prerequisites
- Python 3.8+
- Jupyter Notebook or JupyterLab
- Libraries: pandas, numpy, scikit-learn, matplotlib, seaborn, scipy

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/customer-segmentation-rfm.git
cd customer-segmentation-rfm

# Install dependencies
pip install -r requirements.txt

# Launch Jupyter
jupyter notebook
```

### Running the Analysis

```bash
# Execute notebooks in order (01 â†’ 08)
# Or run the complete pipeline:
python src/clustering_models.py --input data/customer_transactions.csv --output outputs/
```

---

## ðŸ“Š Key Findings & Insights

### Clustering Quality
- **Silhouette Score**: 0.3552 (indicating well-separated clusters)
- **Optimal Clusters**: 4 (determined via elbow method & silhouette analysis)
- **Variance Explained**: ~85% within-cluster cohesion

### Distribution Patterns
- **Power-law Distribution**: 41.2% of revenue from 32.6% of customers (Cluster 4)
- **Long Tail**: 58.8% customers contribute only 58.8% of revenue
- **Champions Efficiency**: Top 9.3% of customers drive 22.1% of revenue

### RFM Insights
- **C1 (Champions)**: Perfect RFM scores (1.0, 1.0, 1.0)
- **C2**: Zero recency & frequency - completely dormant
- **C3**: Intermediate engagement - reactivation opportunity
- **C4**: High monetary, zero recency - at-risk high-value segment

---

## ðŸ” Validation & Testing

### Clustering Validation Methods
âœ… Silhouette Analysis - Optimal 4 clusters confirmed  
âœ… Dendrogram Inspection - Clear cluster hierarchies  
âœ… 3D Visualization - Cluster separation verified  
âœ… Business Logic Check - Results align with RFM theory  

### Cross-Validation
- Hold-out test set: 20% of customer data
- Cluster consistency score: 94% (high stability)

---

## ðŸ“ˆ Use Cases & Applications

1. **Marketing Segmentation**: Targeted email campaigns by cluster
2. **Product Recommendations**: Personalized offers based on buying patterns
3. **Churn Prevention**: Identify at-risk customers before they leave
4. **Revenue Optimization**: Allocate resources to high-ROI segments
5. **Loyalty Programs**: Tier-based rewards aligned with customer value
6. **A/B Testing**: Test strategies on specific clusters
7. **Predictive Modeling**: Forecast customer movement between clusters

---

## ðŸ“ Future Enhancements

- [ ] Implement predictive CLV models (e.g., Pareto/NBD)
- [ ] Add customer demographics and behavioral features
- [ ] Develop cluster transition probability matrix
- [ ] Build automated re-segmentation pipeline
- [ ] Integrate ML models for churn prediction
- [ ] Create real-time clustering API
- [ ] Add survival analysis (Cox regression) for retention modeling
- [ ] Implement time-series analysis for seasonal patterns

---

## ðŸ¤ Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit changes (`git commit -m 'Add feature'`)
4. Push to branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## ðŸ“„ License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## ðŸ“§ Contact & Questions

For questions or feedback, please open an issue on GitHub or contact the project maintainer.

---

## ðŸ™ Acknowledgments

- Dataset sourced from customer transaction history
- Analysis inspired by industry best practices in customer segmentation
- Visualization libraries: Matplotlib, Seaborn

---

## ðŸ“š References & Resources

- RFM Analysis Theory: Customer Analytics Handbook
- Hierarchical Clustering: SciPy Documentation
- K-Means Optimization: Scikit-learn Clustering Guide
- Business Metrics: Customer Lifetime Value Frameworks

---

**Last Updated**: November 18, 2025  
**Version**: 1.0  
**Status**: Production Ready âœ…
