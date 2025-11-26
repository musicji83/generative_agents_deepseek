#!/bin/bash

echo "🎮 Generative Agents Simulation Starter"
echo "========================================"

# Clean Python cache
echo "🧹 Cleaning Python cache..."
find . -name "*.pyc" -delete
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null

# Activate conda environment
echo "🔄 Activating conda environment..."
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator

# Move to backend server directory
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/reverie/backend_server

# Show available simulations
echo ""
echo "📦 Available base simulations:"
ls -1 /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/environment/frontend_server/storage/ | grep "base_"
echo ""

# Get user input
echo "🎯 Quick Start Options:"
echo "1) base_the_ville_isabella_maria_klaus (3 agents - Recommended)"
echo "2) base_the_ville_n25 (25 agents - More API cost)"
echo ""
read -p "Select base simulation (1 or 2): " choice

if [ "$choice" == "1" ]; then
    BASE_SIM="base_the_ville_isabella_maria_klaus"
elif [ "$choice" == "2" ]; then
    BASE_SIM="base_the_ville_n25"
else
    echo "Invalid choice. Using default (3 agents)"
    BASE_SIM="base_the_ville_isabella_maria_klaus"
fi

# Generate unique simulation name with timestamp
TIMESTAMP=$(date +%H%M%S)
NEW_SIM="sim_${TIMESTAMP}"

echo ""
echo "✅ Selected: $BASE_SIM"
echo "📝 New simulation name: $NEW_SIM"
echo ""
echo "🚀 Starting simulation..."
echo "When prompted:"
echo "  1. Enter: $BASE_SIM"
echo "  2. Enter: $NEW_SIM"
echo "  3. Enter: run 10 (or your preferred step count)"
echo ""
echo "========================================="
echo ""

# Start the simulation
python reverie.py