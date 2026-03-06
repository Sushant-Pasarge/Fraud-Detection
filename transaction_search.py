import pandas as pd
import os
from datetime import datetime, timedelta

class TransactionSearch:
    """Advanced search and filter for transaction history"""
    
    def __init__(self, history_file="history.parquet"):
        self.history_file = history_file
        self.df = self.load_history()
    
    def load_history(self):
        """Load transaction history"""
        if os.path.exists(self.history_file):
            try:
                return pd.read_parquet(self.history_file)
            except:
                return pd.DataFrame()
        return pd.DataFrame()
    
    def search(self, query=None, filters=None):
        """Search transactions with filters"""
        if self.df.empty:
            return pd.DataFrame()
        
        result = self.df.copy()
        
        if filters:
            # Date range
            if 'date_from' in filters and filters['date_from']:
                result = result[pd.to_datetime(result['Time']) >= filters['date_from']]
            if 'date_to' in filters and filters['date_to']:
                result = result[pd.to_datetime(result['Time']) <= filters['date_to']]
            
            # Amount range
            if 'amount_min' in filters and filters['amount_min']:
                result = result[result['Amount'] >= filters['amount_min']]
            if 'amount_max' in filters and filters['amount_max']:
                result = result[result['Amount'] <= filters['amount_max']]
            
            # Status
            if 'status' in filters and filters['status'] != 'All':
                result = result[result['Status'].str.contains(filters['status'], case=False, na=False)]
            
            # Country
            if 'country' in filters and filters['country'] != 'All':
                result = result[result['Country'] == filters['country']]
        
        # Text search
        if query:
            mask = result.astype(str).apply(lambda x: x.str.contains(query, case=False, na=False)).any(axis=1)
            result = result[mask]
        
        return result
    
    def get_statistics(self):
        """Get transaction statistics"""
        if self.df.empty:
            return {}
        
        return {
            'total': len(self.df),
            'fraud': len(self.df[self.df['Status'].str.contains('fraud', case=False, na=False)]),
            'total_amount': self.df['Amount'].sum(),
            'avg_amount': self.df['Amount'].mean(),
            'max_amount': self.df['Amount'].max(),
            'countries': self.df['Country'].nunique() if 'Country' in self.df.columns else 0
        }
