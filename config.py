import os
import json
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

@dataclass
class FraudDetectionConfig:
    """Centralized configuration for fraud detection system"""
    
    # Model settings
    ensemble_threshold: float = 0.5
    anomaly_threshold: float = -0.5
    
    # Feature engineering
    velocity_window_hours: int = 1
    max_transactions_per_hour: int = 10
    high_amount_threshold: float = 10000.0
    
    # Monitoring
    drift_detection_window: int = 100
    drift_threshold: float = 0.1
    metrics_history_size: int = 1000
    
    # Alerts
    alert_cooldown_seconds: int = 15
    enable_sound_alerts: bool = True
    enable_sms_alerts: bool = False
    enable_whatsapp_alerts: bool = False
    
    # Twilio credentials
    twilio_account_sid: Optional[str] = None
    twilio_auth_token: Optional[str] = None
    twilio_from_sms: Optional[str] = None
    twilio_to_sms: Optional[str] = None
    
    # File paths
    history_file: str = "history.parquet"
    blocked_cards_file: str = "blocked_cards.json"
    metrics_file: str = "model_metrics.json"
    
    @classmethod
    def from_env(cls):
        """Load configuration from environment variables"""
        return cls(
            twilio_account_sid=os.getenv("TWILIO_ACCOUNT_SID"),
            twilio_auth_token=os.getenv("TWILIO_AUTH_TOKEN"),
            twilio_from_sms=os.getenv("TWILIO_FROM_SMS"),
            twilio_to_sms=os.getenv("TWILIO_TO_SMS"),
        )
    
    @classmethod
    def from_json(cls, path: str = "config.json"):
        """Load configuration from JSON file"""
        if not os.path.exists(path):
            return cls.from_env()
        
        with open(path, 'r') as f:
            data = json.load(f)
        
        return cls(**data)
    
    def to_json(self, path: str = "config.json"):
        """Save configuration to JSON file"""
        data = {
            "ensemble_threshold": self.ensemble_threshold,
            "anomaly_threshold": self.anomaly_threshold,
            "velocity_window_hours": self.velocity_window_hours,
            "max_transactions_per_hour": self.max_transactions_per_hour,
            "high_amount_threshold": self.high_amount_threshold,
            "drift_detection_window": self.drift_detection_window,
            "drift_threshold": self.drift_threshold,
            "metrics_history_size": self.metrics_history_size,
            "alert_cooldown_seconds": self.alert_cooldown_seconds,
            "enable_sound_alerts": self.enable_sound_alerts,
            "enable_sms_alerts": self.enable_sms_alerts,
            "enable_whatsapp_alerts": self.enable_whatsapp_alerts,
            "history_file": self.history_file,
            "blocked_cards_file": self.blocked_cards_file,
            "metrics_file": self.metrics_file,
        }
        
        with open(path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def validate(self) -> tuple[bool, list[str]]:
        """Validate configuration"""
        errors = []
        
        if self.ensemble_threshold < 0 or self.ensemble_threshold > 1:
            errors.append("ensemble_threshold must be between 0 and 1")
        
        if self.velocity_window_hours < 1:
            errors.append("velocity_window_hours must be >= 1")
        
        if self.drift_threshold < 0 or self.drift_threshold > 1:
            errors.append("drift_threshold must be between 0 and 1")
        
        if self.enable_sms_alerts or self.enable_whatsapp_alerts:
            if not all([self.twilio_account_sid, self.twilio_auth_token]):
                errors.append("Twilio credentials required for SMS/WhatsApp alerts")
        
        return len(errors) == 0, errors

# Global config instance
config = FraudDetectionConfig.from_env()
