# 🚂 Railway Deployment Guide for SAINI DRM Bot

## 🚀 Quick Deploy to Railway

### Prerequisites
- Railway account (free signup at [railway.app](https://railway.app))
- Your Telegram bot credentials
- GitHub repository access

### Step 1: Prepare Your Credentials

Get these from:
- **BOT_TOKEN**: [@BotFather](https://t.me/BotFather) on Telegram
- **API_ID & API_HASH**: [my.telegram.org](https://my.telegram.org)
- **OWNER**: Your Telegram User ID

### Step 2: Deploy to Railway

#### Option 1: GitHub Integration (Recommended)
1. **Fork/Clone** this repository to your GitHub
2. **Login** to [Railway](https://railway.app)
3. **New Project** → **Deploy from GitHub repo**
4. **Select** your forked repository
5. **Deploy** - Railway will auto-detect Python and deploy

#### Option 2: Railway CLI
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway link
railway up
```

### Step 3: Configure Environment Variables

In Railway dashboard → **Variables** tab → **New Variable**:

```env
BOT_TOKEN=your_telegram_bot_token
API_ID=your_api_id
API_HASH=your_api_hash
OWNER=your_telegram_user_id
CREDIT=YourName
AUTH_USERS=user1_id,user2_id
```

### Step 4: Verify Deployment

1. **Check Logs**: Railway → Your Project → **Deployments** → View Logs
2. **Bot Status**: Should show "✅ Commands set successfully"
3. **Test Bot**: Send `/start` to your bot on Telegram

## 🔧 Files Configured for Railway

- ✅ **Procfile** - Worker process definition
- ✅ **railway.toml** - Railway configuration
- ✅ **railway.json** - Alternative configuration
- ✅ **nixpacks.toml** - Build configuration
- ✅ **requirements.txt** - Python dependencies
- ✅ **runtime.txt** - Python version
- ✅ **railway_start.py** - Railway-specific startup script

## 📊 Railway Features Used

### Process Type
- **Worker Process**: Runs continuously for Telegram bot polling
- **Auto-restart**: Restarts on crashes
- **Resource Limits**: Optimized for Railway's quotas

### Build Process
- **Nixpacks Builder**: Automatic Python detection
- **FFmpeg Support**: Pre-installed for media processing
- **MP4decrypt**: Compiled during build for DRM content

### Monitoring
- **Health Checks**: Automatic bot status monitoring
- **Logs**: Real-time bot activity logs
- **Metrics**: CPU and memory usage tracking

## 🚨 Important Notes

### Environment Variables
- **Required**: BOT_TOKEN, API_ID, API_HASH, OWNER
- **Sensitive**: Mark as "sealed" in Railway dashboard
- **No .env files**: Railway uses dashboard configuration

### Resource Usage
- **Memory**: ~150-300MB typical usage
- **CPU**: Low usage except during downloads
- **Network**: Depends on bot usage patterns

### File Storage
- **Temporary**: Files stored in `/tmp` during processing
- **No Persistence**: Files don't persist between deployments
- **Auto Cleanup**: Temporary files cleaned automatically

## 🔍 Troubleshooting

### Common Issues

1. **Bot Not Starting**
   ```
   Check environment variables are set correctly
   Verify BOT_TOKEN format: 1234567890:AAAA...
   ```

2. **Import Errors**
   ```
   Railway rebuilding dependencies
   Check requirements.txt includes all packages
   ```

3. **Permission Denied**
   ```
   Verify OWNER ID is correct
   Check AUTH_USERS includes your user ID
   ```

### Debug Commands

Check deployment status:
```bash
railway logs
railway status
```

View environment variables:
```bash
railway variables
```

## ⚡ Performance Optimization

### Railway-Specific Optimizations
- **Worker Process**: Optimized for continuous running
- **Memory Management**: Efficient cleanup after operations
- **Concurrent Processing**: Multiple download threads
- **Health Monitoring**: Auto-restart on failures

### Bot Optimizations
- **Polling Mode**: No webhook setup required
- **Session Management**: In-memory sessions
- **File Processing**: Temporary storage with cleanup
- **Error Handling**: Comprehensive error recovery

## 💡 Tips

1. **Monitor Usage**: Watch Railway dashboard for resource usage
2. **Update Dependencies**: Keep requirements.txt updated
3. **Environment Backup**: Save environment variables securely
4. **Test Locally**: Use railway_start.py to test locally
5. **Log Monitoring**: Check logs regularly for issues

## 🆘 Support

If you encounter issues:
1. Check Railway deployment logs
2. Verify environment variables
3. Test bot commands with OWNER account
4. Review error messages in logs

Your SAINI DRM Bot is now ready for Railway! 🚂✨