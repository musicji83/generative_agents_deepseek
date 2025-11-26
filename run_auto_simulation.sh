#!/bin/bash

# Automated Simulation Runner
# Usage: ./run_auto_simulation.sh [origin] [target] [steps]

ORIGIN=${1:-"base_the_ville_isabella_maria_klaus"}
TARGET=${2:-"auto_sim_$(date +%Y%m%d_%H%M%S)"}
STEPS=${3:-"run 10"}

echo "🚀 Starting Automated Simulation"
echo "📋 Configuration:"
echo "   Origin: $ORIGIN"
echo "   Target: $TARGET"
echo "   Command: $STEPS"
echo ""

# Clean Python cache
echo "🧹 Cleaning Python cache..."
find . -name "*.pyc" -delete 2>/dev/null
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null

# Activate conda environment
echo "🔄 Activating conda environment..."
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator

# Navigate to backend server
cd "$(dirname "$0")/reverie/backend_server"

# Run simulation with CLI arguments (origin, target, command)
echo "🎮 Starting simulation..."
python reverie.py "$ORIGIN" "$TARGET" "$STEPS"

echo ""
echo "✅ Simulation completed!"
