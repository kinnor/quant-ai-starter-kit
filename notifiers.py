"""
Quant AI Starter Kit — Real-Time Alert Dispatcher (Discord & Telegram)
Part of Quantum Gaze Software Inc. Quant AI Suite
"""

import json
import urllib.request
import urllib.parse
from typing import Dict, Any, Optional

class AlertDispatcher:
    def __init__(self, telegram_bot_token: Optional[str] = None, 
                 telegram_chat_id: Optional[str] = None, 
                 discord_webhook_url: Optional[str] = None):
        self.telegram_bot_token = telegram_bot_token
        self.telegram_chat_id = telegram_chat_id
        self.discord_webhook_url = discord_webhook_url

    def send_discord_alert(self, signal: Dict[str, Any]) -> bool:
        """
        Sends formatted trade signal card to Discord via Webhook.
        """
        if not self.discord_webhook_url:
            print("[Dispatcher] Discord Webhook URL not configured. (Alert simulated)")
            return False

        ticker = signal.get("ticker", "UNKNOWN")
        action = signal.get("action", "BUY").upper()
        price = signal.get("price", 0.0)
        stop_loss = signal.get("stop_loss", 0.0)
        take_profit = signal.get("take_profit", 0.0)
        risk_reward = signal.get("risk_reward_ratio", "1:2")

        color = 5763719 if action == "BUY" else 15548997  # Green or Red

        payload = {
            "embeds": [{
                "title": f"🚨 QUANT SIGNAL ALERT: {action} {ticker}",
                "description": f"New quantitative entry signal triggered by **Quantum Gaze Quant Bot**.",
                "color": color,
                "fields": [
                    {"name": "Entry Price", "value": f"${price:,.2f}", "inline": True},
                    {"name": "Stop Loss", "value": f"${stop_loss:,.2f}", "inline": True},
                    {"name": "Take Profit", "value": f"${take_profit:,.2f}", "inline": True},
                    {"name": "Risk/Reward", "value": str(risk_reward), "inline": True},
                    {"name": "Strategy", "value": signal.get("strategy", "Momentum / Mean Reversion"), "inline": True}
                ],
                "footer": {"text": "Quant AI Starter Kit • Quantum Gaze Software Inc."}
            }]
        }

        try:
            req = urllib.request.Request(
                self.discord_webhook_url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json", "User-Agent": "QuantAI/1.0"}
            )
            with urllib.request.urlopen(req) as resp:
                return resp.status in [200, 204]
        except Exception as e:
            print(f"[Dispatcher Error] Failed to send Discord alert: {e}")
            return False

    def send_telegram_alert(self, signal: Dict[str, Any]) -> bool:
        """
        Sends formatted trade signal message to Telegram via Bot API.
        """
        if not self.telegram_bot_token or not self.telegram_chat_id:
            print("[Dispatcher] Telegram Bot Token / Chat ID not configured. (Alert simulated)")
            return False

        ticker = signal.get("ticker", "UNKNOWN")
        action = signal.get("action", "BUY").upper()
        price = signal.get("price", 0.0)
        stop_loss = signal.get("stop_loss", 0.0)
        take_profit = signal.get("take_profit", 0.0)

        msg = (
            f"🚨 *QUANT TRADE SIGNAL: {action} {ticker}*\n\n"
            f"📈 *Entry Price:* ${price:,.2f}\n"
            f"🛑 *Stop Loss:* ${stop_loss:,.2f}\n"
            f"🎯 *Take Profit:* ${take_profit:,.2f}\n"
            f"⚖️ *Risk/Reward:* {signal.get('risk_reward_ratio', '1:2')}\n\n"
            f"🤖 _Powered by Quant AI Starter Kit_"
        )

        url = f"https://api.telegram.org/bot{self.telegram_bot_token}/sendMessage"
        data = urllib.parse.urlencode({
            "chat_id": self.telegram_chat_id,
            "text": msg,
            "parse_mode": "Markdown"
        }).encode("utf-8")

        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "QuantAI/1.0"})
            with urllib.request.urlopen(req) as resp:
                return resp.status == 200
        except Exception as e:
            print(f"[Dispatcher Error] Failed to send Telegram alert: {e}")
            return False

if __name__ == "__main__":
    sample_signal = {
        "ticker": "NVDA",
        "action": "BUY",
        "price": 128.50,
        "stop_loss": 124.00,
        "take_profit": 137.50,
        "risk_reward_ratio": "1:2",
        "strategy": "Volatility Breakout + Mean Reversion"
    }

    dispatcher = AlertDispatcher()
    print("Testing Notification Dispatcher with sample signal:")
    dispatcher.send_discord_alert(sample_signal)
    dispatcher.send_telegram_alert(sample_signal)
    print("Notification Dispatcher module initialized successfully.")
