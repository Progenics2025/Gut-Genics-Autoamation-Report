/**
 * IMPROVED GRAPH IMPLEMENTATIONS FOR GUT GENICS REPORT
 * 
 * This file contains enhanced versions of all charts with:
 * - Better visual design
 * - Data labels
 * - Animations
 * - Improved tooltips
 * - Consistent color schemes
 * - Better accessibility
 */

// ============================================
// CONFIGURATION & CONSTANTS
// ============================================

const COLORS = {
    excellent: '#2ecc71',
    good: '#3498db',
    moderate: '#f39c12',
    poor: '#e74c3c',
    critical: '#c0392b',
    beneficial: 'rgba(46, 204, 113, 0.8)',
    pathogenic: 'rgba(231, 76, 60, 0.8)',
    primary: 'rgba(52, 152, 219, 0.8)',
    secondary: 'rgba(46, 204, 113, 0.6)',
    tertiary: 'rgba(155, 89, 182, 0.7)'
};

const CHART_DEFAULTS = {
    font: {
        family: "'Inter', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
        size: 13,
        weight: 'normal'
    },
    animation: {
        duration: 1500,
        easing: 'easeInOutQuart'
    },
    tooltip: {
        backgroundColor: 'rgba(0, 0, 0, 0.9)',
        padding: 16,
        titleFont: { size: 15, weight: 'bold' },
        bodyFont: { size: 14 },
        cornerRadius: 8,
        displayColors: true,
        borderColor: 'rgba(255, 255, 255, 0.1)',
        borderWidth: 1
    }
};

// Apply global defaults
Chart.defaults.font.family = CHART_DEFAULTS.font.family;
Chart.defaults.font.size = CHART_DEFAULTS.font.size;
Chart.defaults.color = '#555';

// ============================================
// UTILITY FUNCTIONS
// ============================================

function getInterpretation(value, thresholds) {
    if (value >= thresholds.excellent) return '✓ Excellent';
    if (value >= thresholds.good) return '○ Good';
    if (value >= thresholds.moderate) return '⚠ Moderate';
    return '✗ Needs Attention';
}

function createGradient(ctx, color1, color2) {
    const gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, color1);
    gradient.addColorStop(1, color2);
    return gradient;
}

// ============================================
// 1. IMPROVED ALPHA/BETA DIVERSITY CHART
// ============================================

function createAlphaBetaDiversityChart(canvasId) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    new Chart(ctx, {
        type: 'scatter',
        data: {
            datasets: [
                {
                    label: 'Your Microbiome',
                    data: [
                        {x: 3.2, y: 0.75},
                        {x: 3.5, y: 0.78},
                        {x: 3.1, y: 0.72}
                    ],
                    backgroundColor: 'rgba(46, 204, 113, 0.7)',
                    borderColor: 'rgb(46, 204, 113)',
                    borderWidth: 3,
                    pointRadius: 8,
                    pointHoverRadius: 12,
                    pointStyle: 'circle'
                },
                {
                    label: 'Healthy Reference',
                    data: [
                        {x: 3.3, y: 0.76},
                        {x: 3.4, y: 0.74},
                        {x: 3.2, y: 0.77}
                    ],
                    backgroundColor: 'rgba(52, 152, 219, 0.6)',
                    borderColor: 'rgb(52, 152, 219)',
                    borderWidth: 3,
                    pointRadius: 7,
                    pointHoverRadius: 11,
                    pointStyle: 'rectRot'
                },
                {
                    label: 'Dysbiotic Pattern',
                    data: [
                        {x: 2.1, y: 0.45},
                        {x: 1.9, y: 0.42},
                        {x: 2.2, y: 0.48}
                    ],
                    backgroundColor: 'rgba(231, 76, 60, 0.6)',
                    borderColor: 'rgb(231, 76, 60)',
                    borderWidth: 3,
                    pointRadius: 7,
                    pointHoverRadius: 11,
                    pointStyle: 'triangle'
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true,
                    position: 'top',
                    labels: {
                        font: {size: 14, weight: 'bold'},
                        padding: 20,
                        usePointStyle: true,
                        pointStyle: 'circle'
                    }
                },
                tooltip: {
                    ...CHART_DEFAULTS.tooltip,
                    callbacks: {
                        label: function(context) {
                            const label = context.dataset.label || '';
                            const x = context.parsed.x.toFixed(2);
                            const y = context.parsed.y.toFixed(3);
                            return `${label}: α=${x}, β=${y}`;
                        },
                        afterLabel: function(context) {
                            if (context.datasetIndex === 0) {
                                return context.parsed.x >= 3.0 ? 
                                    '✓ Healthy diversity level' : 
                                    '⚠ Consider improving diversity';
                            }
                            return '';
                        }
                    }
                },
                // Add annotation plugin for reference zones (requires chartjs-plugin-annotation)
                annotation: {
                    annotations: {
                        healthyZone: {
                            type: 'box',
                            xMin: 3.0,
                            xMax: 4.0,
                            yMin: 0.65,
                            yMax: 0.85,
                            backgroundColor: 'rgba(46, 204, 113, 0.1)',
                            borderColor: 'rgba(46, 204, 113, 0.3)',
                            borderWidth: 1,
                            label: {
                                display: true,
                                content: 'Healthy Range',
                                position: 'center',
                                font: {size: 12, weight: 'bold'},
                                color: '#2ecc71'
                            }
                        },
                        dysbioticZone: {
                            type: 'box',
                            xMin: 1.5,
                            xMax: 2.5,
                            yMin: 0.3,
                            yMax: 0.55,
                            backgroundColor: 'rgba(231, 76, 60, 0.1)',
                            borderColor: 'rgba(231, 76, 60, 0.3)',
                            borderWidth: 1,
                            label: {
                                display: true,
                                content: 'Dysbiotic Range',
                                position: 'center',
                                font: {size: 12, weight: 'bold'},
                                color: '#e74c3c'
                            }
                        }
                    }
                }
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: 'Alpha Diversity (Shannon Index)',
                        font: {size: 15, weight: 'bold'},
                        color: '#333'
                    },
                    min: 1.5,
                    max: 4,
                    ticks: {
                        font: {size: 12},
                        color: '#666'
                    },
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)',
                        drawBorder: false
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: 'Beta Diversity (Bray-Curtis)',
                        font: {size: 15, weight: 'bold'},
                        color: '#333'
                    },
                    min: 0.3,
                    max: 0.9,
                    ticks: {
                        font: {size: 12},
                        color: '#666'
                    },
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)',
                        drawBorder: false
                    }
                }
            },
            animation: {
                ...CHART_DEFAULTS.animation,
                onProgress: function(animation) {
                    // Optional: Custom animation progress handling
                }
            }
        }
    });
}

// ============================================
// 2. IMPROVED KINGDOM DISTRIBUTION (PLOTLY)
// ============================================

function createKingdomDistributionChart(divId) {
    const element = document.getElementById(divId);
    if (!element) return;

    const data = [{
        x: ['Bacteria', 'Archaea', 'Fungi', 'Viruses', 'Protozoa'],
        y: [85, 8, 4, 2, 1],
        mode: 'markers',
        marker: {
            size: [80, 40, 28, 18, 12],
            color: ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#9b59b6'],
            opacity: 0.8,
            line: {
                color: '#fff',
                width: 3
            },
            gradient: {
                type: 'radial',
                color: ['rgba(46, 204, 113, 0.3)', '#2ecc71']
            }
        },
        text: [
            'Bacteria: 85%<br>Dominant kingdom',
            'Archaea: 8%<br>Methane production',
            'Fungi: 4%<br>Mycobiome balance',
            'Viruses: 2%<br>Bacteriophages',
            'Protozoa: 1%<br>Rare presence'
        ],
        hovertemplate: '<b>%{x}</b><br>%{text}<extra></extra>',
        type: 'scatter'
    }];

    const layout = {
        title: {
            text: 'Microbial Kingdom Distribution',
            font: {
                size: 18,
                weight: 'bold',
                family: "'Inter', sans-serif",
                color: '#333'
            }
        },
        xaxis: {
            title: {
                text: 'Kingdom Type',
                font: {size: 14, weight: 'bold'}
            },
            tickfont: {size: 12},
            gridcolor: 'rgba(0, 0, 0, 0.05)',
            showline: false
        },
        yaxis: {
            title: {
                text: 'Relative Abundance (%)',
                font: {size: 14, weight: 'bold'}
            },
            tickfont: {size: 12},
            gridcolor: 'rgba(0, 0, 0, 0.05)',
            showline: false,
            range: [0, 100]
        },
        hovermode: 'closest',
        margin: {t: 60, b: 60, l: 70, r: 40},
        plot_bgcolor: 'rgba(0, 0, 0, 0)',
        paper_bgcolor: 'rgba(0, 0, 0, 0)',
        font: {
            family: "'Inter', 'Segoe UI', sans-serif",
            size: 13,
            color: '#555'
        },
        annotations: [
            {
                x: 'Bacteria',
                y: 85,
                text: '85%',
                showarrow: false,
                font: {size: 14, weight: 'bold', color: '#2ecc71'},
                yshift: 15
            }
        ]
    };

    const config = {
        responsive: true,
        displayModeBar: true,
        displaylogo: false,
        modeBarButtonsToRemove: ['pan2d', 'lasso2d', 'select2d']
    };

    Plotly.newPlot(element, data, layout, config);
}

// ============================================
// 3. IMPROVED FAMILY DISTRIBUTION (SANKEY)
// ============================================

function createFamilyDistributionSankey(divId) {
    const element = document.getElementById(divId);
    if (!element) return;

    // Actual Sankey diagram showing Phylum -> Family hierarchy
    const data = [{
        type: 'sankey',
        orientation: 'h',
        node: {
            pad: 15,
            thickness: 20,
            line: {
                color: 'white',
                width: 2
            },
            label: [
                // Phyla (0-2)
                'Bacteroidetes', 'Firmicutes', 'Actinobacteria',
                // Families (3-8)
                'Bacteroidaceae', 'Prevotellaceae', 'Lachnospiraceae', 
                'Ruminococcaceae', 'Faecalibacterium', 'Bifidobacteriaceae'
            ],
            color: [
                // Phyla colors
                '#3498db', '#2ecc71', '#9b59b6',
                // Family colors
                '#5dade2', '#85c1e9', '#58d68d', '#73c6b6', '#7dcea0', '#af7ac5'
            ],
            customdata: [
                '45%', '48%', '7%',  // Phyla percentages
                '28%', '17%', '22%', '18%', '15%', '7%'  // Family percentages
            ],
            hovertemplate: '<b>%{label}</b><br>Abundance: %{customdata}<extra></extra>'
        },
        link: {
            source: [0, 0, 1, 1, 1, 2],  // From phylum
            target: [3, 4, 5, 6, 7, 8],  // To family
            value: [28, 17, 22, 18, 15, 7],  // Abundance
            color: [
                'rgba(52, 152, 219, 0.4)',
                'rgba(52, 152, 219, 0.4)',
                'rgba(46, 204, 113, 0.4)',
                'rgba(46, 204, 113, 0.4)',
                'rgba(46, 204, 113, 0.4)',
                'rgba(155, 89, 182, 0.4)'
            ],
            hovertemplate: '%{source.label} → %{target.label}<br>Abundance: %{value}%<extra></extra>'
        }
    }];

    const layout = {
        title: {
            text: 'Taxonomic Family Distribution<br><sub>Hierarchical flow from Phylum to Family</sub>',
            font: {
                size: 18,
                weight: 'bold',
                family: "'Inter', sans-serif"
            }
        },
        font: {
            family: "'Inter', 'Segoe UI', sans-serif",
            size: 13
        },
        margin: {t: 80, b: 40, l: 40, r: 40},
        plot_bgcolor: 'rgba(0, 0, 0, 0)',
        paper_bgcolor: 'rgba(0, 0, 0, 0)'
    };

    const config = {
        responsive: true,
        displayModeBar: true,
        displaylogo: false
    };

    Plotly.newPlot(element, data, layout, config);
}

// ============================================
// 4. IMPROVED HEALTHY COMPARISON (RADAR)
// ============================================

function createHealthyComparisonChart(canvasId) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    new Chart(ctx, {
        type: 'radar',
        data: {
            labels: [
                'Diversity',
                'Beneficial Species',
                'Short-Chain Fatty Acids',
                'Stability',
                'Resilience',
                'Immune Support'
            ],
            datasets: [
                {
                    label: 'Your Microbiome',
                    data: [72, 68, 75, 70, 65, 72],
                    borderColor: 'rgb(52, 152, 219)',
                    backgroundColor: 'rgba(52, 152, 219, 0.25)',
                    borderWidth: 3,
                    pointRadius: 5,
                    pointHoverRadius: 8,
                    pointBackgroundColor: 'rgb(52, 152, 219)',
                    pointBorderColor: '#fff',
                    pointBorderWidth: 2
                },
                {
                    label: 'Healthy Reference',
                    data: [80, 80, 85, 80, 80, 85],
                    borderColor: 'rgb(46, 204, 113)',
                    backgroundColor: 'rgba(46, 204, 113, 0.15)',
                    borderWidth: 2,
                    borderDash: [5, 5],
                    pointRadius: 4,
                    pointHoverRadius: 7,
                    pointBackgroundColor: 'rgb(46, 204, 113)',
                    pointBorderColor: '#fff',
                    pointBorderWidth: 2
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'top',
                    labels: {
                        font: {size: 14, weight: 'bold'},
                        padding: 20,
                        usePointStyle: true
                    }
                },
                tooltip: {
                    ...CHART_DEFAULTS.tooltip,
                    callbacks: {
                        label: function(context) {
                            const label = context.dataset.label;
                            const value = context.parsed.r;
                            const interpretation = getInterpretation(value, {
                                excellent: 80,
                                good: 70,
                                moderate: 60
                            });
                            return `${label}: ${value}% ${interpretation}`;
                        }
                    }
                }
            },
            scales: {
                r: {
                    beginAtZero: true,
                    max: 100,
                    min: 0,
                    ticks: {
                        stepSize: 20,
                        font: {size: 11},
                        backdropColor: 'rgba(255, 255, 255, 0.9)',
                        backdropPadding: 4,
                        color: '#666'
                    },
                    angleLines: {
                        color: 'rgba(0, 0, 0, 0.1)',
                        lineWidth: 1
                    },
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)',
                        circular: true
                    },
                    pointLabels: {
                        font: {
                            size: 13,
                            weight: '500'
                        },
                        color: '#333'
                    }
                }
            },
            animation: CHART_DEFAULTS.animation
        }
    });
}

// ============================================
// 5. COMBINED VITAMIN PRODUCTION CHART
// ============================================

function createCombinedVitaminChart(canvasId) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const vitamins = ['B1', 'B2', 'B3', 'B5', 'B6', 'B7', 'B9', 'B12', 'C', 'K2'];
    const productions = [72, 68, 75, 70, 65, 78, 73, 62, 58, 71];

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: vitamins,
            datasets: [{
                label: 'Production Level (%)',
                data: productions,
                backgroundColor: productions.map(val => {
                    if (val >= 75) return COLORS.excellent;
                    if (val >= 65) return COLORS.good;
                    if (val >= 55) return COLORS.moderate;
                    return COLORS.poor;
                }),
                borderColor: productions.map(val => {
                    if (val >= 75) return '#27ae60';
                    if (val >= 65) return '#2980b9';
                    if (val >= 55) return '#d68910';
                    return '#c0392b';
                }),
                borderWidth: 2,
                borderRadius: 6,
                borderSkipped: false
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    ...CHART_DEFAULTS.tooltip,
                    callbacks: {
                        label: function(context) {
                            const value = context.parsed.y;
                            const status = value >= 70 ? '✓ Adequate' : '⚠ Needs improvement';
                            return `Production: ${value}% - ${status}`;
                        }
                    }
                },
                datalabels: {
                    anchor: 'end',
                    align: 'top',
                    formatter: (value) => value + '%',
                    font: {
                        weight: 'bold',
                        size: 11
                    },
                    color: '#333'
                }
            },
            scales: {
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        font: {size: 12, weight: 'bold'},
                        color: '#333'
                    }
                },
                y: {
                    beginAtZero: true,
                    max: 100,
                    ticks: {
                        callback: (value) => value + '%',
                        font: {size: 11},
                        color: '#666'
                    },
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)',
                        drawBorder: false
                    },
                    title: {
                        display: true,
                        text: 'Production Level (%)',
                        font: {size: 14, weight: 'bold'},
                        color: '#333'
                    }
                }
            },
            animation: {
                ...CHART_DEFAULTS.animation,
                delay: (context) => context.dataIndex * 100
            }
        }
    });
}

// ============================================
// 6. COMBINED SCFA PRODUCTION CHART
// ============================================

function createCombinedSCFAChart(canvasId) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
            datasets: [
                {
                    label: 'Acetate (mmol/L)',
                    data: [42, 45, 48, 50],
                    borderColor: 'rgb(52, 152, 219)',
                    backgroundColor: 'rgba(52, 152, 219, 0.1)',
                    borderWidth: 3,
                    tension: 0.4,
                    fill: true,
                    pointRadius: 6,
                    pointHoverRadius: 9,
                    pointBackgroundColor: 'rgb(52, 152, 219)',
                    pointBorderColor: '#fff',
                    pointBorderWidth: 2
                },
                {
                    label: 'Propionate (mmol/L)',
                    data: [18, 19, 21, 22],
                    borderColor: 'rgb(46, 204, 113)',
                    backgroundColor: 'rgba(46, 204, 113, 0.1)',
                    borderWidth: 3,
                    tension: 0.4,
                    fill: true,
                    pointRadius: 6,
                    pointHoverRadius: 9,
                    pointBackgroundColor: 'rgb(46, 204, 113)',
                    pointBorderColor: '#fff',
                    pointBorderWidth: 2
                },
                {
                    label: 'Butyrate (mmol/L)',
                    data: [12, 13, 14, 15],
                    borderColor: 'rgb(155, 89, 182)',
                    backgroundColor: 'rgba(155, 89, 182, 0.1)',
                    borderWidth: 3,
                    tension: 0.4,
                    fill: true,
                    pointRadius: 6,
                    pointHoverRadius: 9,
                    pointBackgroundColor: 'rgb(155, 89, 182)',
                    pointBorderColor: '#fff',
                    pointBorderWidth: 2
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: 'index',
                intersect: false
            },
            plugins: {
                legend: {
                    position: 'top',
                    labels: {
                        font: {size: 14, weight: 'bold'},
                        padding: 20,
                        usePointStyle: true
                    }
                },
                tooltip: {
                    ...CHART_DEFAULTS.tooltip,
                    callbacks: {
                        afterLabel: function(context) {
                            const datasetIndex = context.datasetIndex;
                            const weekIndex = context.dataIndex;
                            if (weekIndex > 0) {
                                const prevValue = context.dataset.data[weekIndex - 1];
                                const currValue = context.parsed.y;
                                const change = ((currValue - prevValue) / prevValue * 100).toFixed(1);
                                return `Change: ${change > 0 ? '+' : ''}${change}%`;
                            }
                            return '';
                        }
                    }
                },
                annotation: {
                    annotations: {
                        targetLine: {
                            type: 'line',
                            yMin: 50,
                            yMax: 50,
                            borderColor: 'rgba(46, 204, 113, 0.5)',
                            borderWidth: 2,
                            borderDash: [5, 5],
                            label: {
                                display: true,
                                content: 'Target: Acetate 50 mmol/L',
                                position: 'end',
                                font: {size: 11},
                                color: '#2ecc71'
                            }
                        }
                    }
                }
            },
            scales: {
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        font: {size: 12, weight: '500'},
                        color: '#333'
                    }
                },
                y: {
                    beginAtZero: true,
                    ticks: {
                        font: {size: 11},
                        color: '#666'
                    },
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)',
                        drawBorder: false
                    },
                    title: {
                        display: true,
                        text: 'Production Level (mmol/L)',
                        font: {size: 14, weight: 'bold'},
                        color: '#333'
                    }
                }
            },
            animation: CHART_DEFAULTS.animation
        }
    });
}

// ============================================
// INITIALIZE ALL CHARTS
// ============================================

function initializeAllCharts() {
    console.log('Initializing improved charts...');
    
    // Initialize each chart
    createAlphaBetaDiversityChart('alphaBetaDiversityChart');
    createKingdomDistributionChart('kingdomDistributionChart');
    createFamilyDistributionSankey('familyDistributionChart');
    createHealthyComparisonChart('healthyComparisonChart');
    
    // Create new combined charts
    createCombinedVitaminChart('combinedVitaminChart');
    createCombinedSCFAChart('combinedSCFAChart');
    
    console.log('All charts initialized successfully!');
}

// ============================================
// EXECUTE ON DOM READY
// ============================================

// Wait for DOM and Chart.js to be ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeAllCharts);
} else {
    // DOMContentLoaded already fired
    initializeAllCharts();
}

// Optional: Re-initialize charts on window resize with debounce
let resizeTimer;
window.addEventListener('resize', function() {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function() {
        console.log('Window resized - charts will auto-adjust');
        // Charts automatically resize with responsive: true
    }, 250);
});
