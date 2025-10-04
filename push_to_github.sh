#!/bin/bash

# Vayu Mitra GitHub Push Script
# Smart India Hackathon 2025

if [ $# -eq 0 ]; then
    echo "🐙 Vayu Mitra GitHub Push Script"
    echo "==============================="
    echo ""
    echo "Usage: $0 <GITHUB_REPOSITORY_URL>"
    echo ""
    echo "Example:"
    echo "  $0 https://github.com/yourusername/vayu-mitra.git"
    echo ""
    echo "Or if you want to set up manually:"
    echo "  git remote add origin <URL>"
    echo "  git branch -M main"
    echo "  git push -u origin main"
    exit 1
fi

GITHUB_URL=$1

echo "🐙 Pushing Vayu Mitra to GitHub"
echo "==============================="
echo "Repository URL: $GITHUB_URL"
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "❌ Git repository not initialized. Run ./setup_github.sh first."
    exit 1
fi

# Add remote origin
echo "🔗 Adding remote origin..."
git remote add origin $GITHUB_URL 2>/dev/null || git remote set-url origin $GITHUB_URL

# Set main branch
echo "🌿 Setting main branch..."
git branch -M main

# Push to GitHub
echo "📤 Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo "🔗 Repository: $GITHUB_URL"
    echo ""
    echo "📊 Repository status:"
    git status
else
    echo ""
    echo "❌ Failed to push to GitHub. Please check:"
    echo "1. Repository URL is correct"
    echo "2. You have access to the repository"
    echo "3. GitHub credentials are configured"
    echo ""
    echo "💡 Try running:"
    echo "  git remote -v"
    echo "  git status"
fi
