import pandas as pd
import plotly.graph_objects as go

class BenchmarkComparison:
    """Compare your fraud detection performance against industry standards"""
    
    def __init__(self):
        self.industry_benchmarks = {
            'E-commerce': {'accuracy': 95.0, 'precision': 88.0, 'recall': 85.0, 'f1': 86.5},
            'Banking': {'accuracy': 97.0, 'precision': 92.0, 'recall': 89.0, 'f1': 90.5},
            'Insurance': {'accuracy': 94.0, 'precision': 86.0, 'recall': 83.0, 'f1': 84.5},
            'Healthcare': {'accuracy': 96.0, 'precision': 90.0, 'recall': 87.0, 'f1': 88.5},
            'Telecom': {'accuracy': 93.0, 'precision': 85.0, 'recall': 82.0, 'f1': 83.5}
        }
    
    def compare(self, your_metrics, industry='Banking'):
        """Compare your metrics against industry benchmark"""
        benchmark = self.industry_benchmarks.get(industry, self.industry_benchmarks['Banking'])
        
        comparison = {}
        for metric in ['accuracy', 'precision', 'recall', 'f1']:
            your_value = your_metrics.get(metric, 0)
            bench_value = benchmark[metric]
            diff = your_value - bench_value
            comparison[metric] = {
                'yours': your_value,
                'benchmark': bench_value,
                'difference': diff,
                'status': '✅ Above' if diff >= 0 else '⚠️ Below'
            }
        
        return comparison
    
    def create_comparison_chart(self, your_metrics, industry='Banking'):
        """Create radar chart comparing metrics"""
        benchmark = self.industry_benchmarks.get(industry, self.industry_benchmarks['Banking'])
        
        categories = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
        your_values = [your_metrics.get(k, 0) for k in ['accuracy', 'precision', 'recall', 'f1']]
        bench_values = [benchmark[k] for k in ['accuracy', 'precision', 'recall', 'f1']]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=your_values,
            theta=categories,
            fill='toself',
            name='Your System',
            line_color='#667eea'
        ))
        
        fig.add_trace(go.Scatterpolar(
            r=bench_values,
            theta=categories,
            fill='toself',
            name=f'{industry} Benchmark',
            line_color='#f5576c'
        ))
        
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=True,
            title=f"Performance vs {industry} Industry Benchmark"
        )
        
        return fig
    
    def get_recommendations(self, comparison):
        """Get improvement recommendations based on comparison"""
        recommendations = []
        
        for metric, data in comparison.items():
            if data['difference'] < 0:
                recommendations.append(f"⚠️ Improve {metric.title()}: Currently {data['difference']:.1f}% below benchmark")
        
        if not recommendations:
            recommendations.append("✅ Excellent! All metrics above industry benchmark")
        
        return recommendations
