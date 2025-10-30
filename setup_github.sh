#!/bin/bash
#
# Setup script for connecting this project to your personal GitHub repository
#

set -e

echo "🔧 GitHub Repository Setup"
echo "=========================="
echo

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Get GitHub username
echo -e "${BLUE}Please enter your GitHub username:${NC}"
read -p "Username: " GITHUB_USERNAME

if [ -z "$GITHUB_USERNAME" ]; then
    echo "❌ Username cannot be empty"
    exit 1
fi

# Get GitHub email
echo
echo -e "${BLUE}Please enter your GitHub email:${NC}"
read -p "Email: " GITHUB_EMAIL

if [ -z "$GITHUB_EMAIL" ]; then
    echo "❌ Email cannot be empty"
    exit 1
fi

# Get repository name
echo
echo -e "${BLUE}Enter repository name (default: spark-standalone-cluster-on-docker):${NC}"
read -p "Repository name: " REPO_NAME
REPO_NAME=${REPO_NAME:-spark-standalone-cluster-on-docker}

# Configure git
echo
echo "⚙️  Configuring git..."
git config user.name "$GITHUB_USERNAME"
git config user.email "$GITHUB_EMAIL"

echo -e "${GREEN}✅ Git configured:${NC}"
echo "   Name: $(git config user.name)"
echo "   Email: $(git config user.email)"

# Show current remote
echo
echo "📍 Current remote:"
git remote -v

# Ask if user wants to change remote
echo
echo -e "${YELLOW}Do you want to change the remote to your personal repository?${NC}"
echo "   New URL will be: https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
read -p "Change remote? (y/n): " CHANGE_REMOTE

if [ "$CHANGE_REMOTE" = "y" ] || [ "$CHANGE_REMOTE" = "Y" ]; then
    echo
    echo "🔄 Updating git remote..."

    # Rename current origin to upstream (to keep access to original repo)
    git remote rename origin upstream 2>/dev/null || echo "   (origin already renamed or doesn't exist)"

    # Add new origin pointing to your repo
    git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git" 2>/dev/null || \
    git remote set-url origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

    echo -e "${GREEN}✅ Remote updated!${NC}"
    echo
    echo "📍 New remotes:"
    git remote -v

    echo
    echo -e "${YELLOW}⚠️  Important:${NC} You need to create the repository on GitHub first!"
    echo
    echo "   Create repository at: ${BLUE}https://github.com/new${NC}"
    echo "   Repository name: ${BLUE}$REPO_NAME${NC}"
    echo "   Description: Apache Spark 3.4.4 Standalone Cluster on Docker with JupyterLab 4.4.10"
    echo "   Visibility: Public or Private (your choice)"
    echo "   ❗ Do NOT initialize with README, .gitignore, or license"
    echo
    read -p "Press Enter when you've created the repository on GitHub..."
fi

# Show git status
echo
echo "📊 Current git status:"
git status --short

# Ask about staging changes
echo
echo -e "${YELLOW}Do you want to stage all changes for commit?${NC}"
read -p "Stage changes? (y/n): " STAGE_CHANGES

if [ "$STAGE_CHANGES" = "y" ] || [ "$STAGE_CHANGES" = "Y" ]; then
    echo
    echo "📦 Staging changes..."
    git add .

    echo -e "${GREEN}✅ Changes staged${NC}"
    echo
    git status --short

    # Ask about commit
    echo
    echo -e "${BLUE}Enter commit message (default: 'feat: upgrade to Spark 3.4.4 and JupyterLab 4.4.10 with Python client'):${NC}"
    read -p "Message: " COMMIT_MSG
    COMMIT_MSG=${COMMIT_MSG:-"feat: upgrade to Spark 3.4.4 and JupyterLab 4.4.10 with Python client"}

    echo
    echo "💾 Creating commit..."
    git commit -m "$COMMIT_MSG"

    echo -e "${GREEN}✅ Commit created${NC}"

    # Ask about push
    if [ "$CHANGE_REMOTE" = "y" ] || [ "$CHANGE_REMOTE" = "Y" ]; then
        echo
        echo -e "${YELLOW}Do you want to push to GitHub now?${NC}"
        read -p "Push to origin? (y/n): " DO_PUSH

        if [ "$DO_PUSH" = "y" ] || [ "$DO_PUSH" = "Y" ]; then
            echo
            echo "🚀 Pushing to GitHub..."

            # Try to push
            if git push -u origin master 2>&1; then
                echo
                echo -e "${GREEN}✅ Successfully pushed to GitHub!${NC}"
                echo
                echo "   View your repository at:"
                echo "   ${BLUE}https://github.com/$GITHUB_USERNAME/$REPO_NAME${NC}"
            else
                echo
                echo -e "${YELLOW}⚠️  Push failed. You may need to authenticate.${NC}"
                echo
                echo "   Try one of these options:"
                echo "   1. Use GitHub CLI: gh auth login"
                echo "   2. Use SSH instead of HTTPS"
                echo "   3. Create a Personal Access Token"
                echo
                echo "   Then run: git push -u origin master"
            fi
        fi
    fi
fi

echo
echo "═══════════════════════════════════════════════════════════"
echo -e "${GREEN}✅ Setup complete!${NC}"
echo "═══════════════════════════════════════════════════════════"
echo
echo "📝 Next steps:"
echo "   1. Make sure repository exists on GitHub"
echo "   2. If you haven't pushed yet: git push -u origin master"
echo "   3. Start working on your project!"
echo
echo "🔗 Useful commands:"
echo "   git status          - Check current status"
echo "   git log --oneline   - View commit history"
echo "   git push            - Push changes to GitHub"
echo "   git pull            - Pull latest changes"
echo
