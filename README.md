# Vonage Balance Transfer Manager

A Streamlit web application for managing Vonage account balance transfers.

## Features

- **Secure Authentication**: Login with your Vonage API credentials
- **Balance Transfers**: Transfer funds between Vonage accounts
- **Quick Amount Presets**: Fast selection of common transfer amounts ($5, $10, $25, $50, $100)
- **Balance Checking**: Check account balances with separate credentials
- **Enhanced UI/UX**: Modern, responsive interface with visual feedback

## Local Development

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd vonage-balance-transfer-app
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

## Deployment to Streamlit Cloud

### Step 1: Push to GitHub

1. Initialize git repository (if not already done):
```bash
git init
git add .
git commit -m "Initial commit"
```

2. Create a new repository on GitHub

3. Push your code:
```bash
git remote add origin <your-github-repo-url>
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository: `<your-username>/vonage-balance-transfer-app`
5. Set the main file path: `app.py`
6. Click "Deploy"

Your app will be live at: `https://<your-app-name>.streamlit.app`

## Usage

### 1. Authentication
- Enter your Vonage API Key and API Secret
- Click "Conectar" to validate and login
- Credentials are stored only for the current session

### 2. Transfer Balance
- Enter the source account API Key
- Enter the destination account API Key
- Select an amount using preset buttons or enter a custom amount
- Optionally add a reference note
- Click "Transferir Fondos" to execute the transfer

### 3. Check Balance
- In the "Consultar Saldo de Cuenta" section
- Enter the account's API Key and API Secret
- Click "Consultar Saldo" to view the balance

## Security Notes

- All credentials are session-only and never stored permanently
- API credentials are transmitted securely over HTTPS
- No account information is saved or cached

## API Documentation

This application uses the Vonage Balance Transfer API:
- [Vonage API Documentation](https://developer.vonage.com/)

## Requirements

- `streamlit>=1.28.0`
- `requests>=2.31.0`

## License

This project is provided as-is for managing Vonage account transfers.

## Support

For issues or questions about:
- **The Vonage API**: Contact [Vonage Support](https://www.vonage.com/support/)
- **This Application**: Open an issue in this repository
