/**
 * DYNAMIC CHART IMPLEMENTATIONS FOR GUT GENICS REPORT
 */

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

Chart.defaults.font.family = CHART_DEFAULTS.font.family;
Chart.defaults.font.size = CHART_DEFAULTS.font.size;
Chart.defaults.color = '#555';

function getInterpretation(value, thresholds) {
    if (value >= thresholds.excellent) return '✓ Excellent';
    if (value >= thresholds.good) return '○ Good';
    if (value >= thresholds.moderate) return '⚠ Moderate';
    return '✗ Needs Attention';
}

function safeParse(data) {
    if (typeof data === 'string') {
        try {
            // Replace single quotes with double quotes for valid JSON
            return JSON.parse(data.replace(/'/g, '"'));
        } catch (e) {
            console.warn("Failed to parse JSON data:", data, e);
            return [];
        }
    }
    return data;
}

// 1. Alpha/Beta Diversity (Plotly Box/Scatter)
function createAlphaBetaDiversityChart(canvasId, yourValue, title = 'Alpha Diversity', healthyRange = [100, 250]) {
    const el = document.getElementById(canvasId);
    if (!el) return;

    // Simulate healthy distribution
    const healthyValues = [healthyRange[0], (healthyRange[0] + healthyRange[1]) / 2, healthyRange[1]];
    // In a real scenario, this should be real distribution data

    const trace1 = {
        y: healthyValues, // Box plot expects array
        x: Array(healthyValues.length).fill('Healthy Samples'),
        type: 'box',
        name: 'Healthy Samples',
        marker: { color: COLORS.good },
        boxmean: true,
        jitter: 0.3,
        pointpos: -1.8
    };

    const trace2 = {
        y: [yourValue],
        x: ['Your Sample'],
        type: 'scatter',
        mode: 'markers+lines',
        marker: {
            symbol: 'line-ew',
            color: COLORS.poor,
            size: 50,
            line: { width: 5 }
        },
        name: 'Your Sample'
    };

    const layout = {
        title: { text: title, font: { size: 18 } },
        yaxis: { title: 'Score', range: [0, Math.max(yourValue * 1.2, healthyRange[1] * 1.2)] },
        xaxis: { showgrid: false },
        showlegend: false,
        margin: { t: 50, b: 40, l: 60, r: 20 }
    };

    Plotly.newPlot(canvasId, [trace1, trace2], layout, { responsive: true });
}

// 2. Kingdom Distribution (Plotly Bubble)
function createKingdomDistributionChart(divId, dataValues) {
    const element = document.getElementById(divId);
    if (!element) return;

    dataValues = safeParse(dataValues);
    if (!dataValues || dataValues.length === 0) return;

    const labels = ['Bacteria', 'Archaea', 'Fungi', 'Viruses', 'Protozoa'];
    // Ensure data length matches
    const yData = dataValues.slice(0, 5);

    const data = [{
        x: labels,
        y: yData,
        mode: 'markers',
        marker: {
            size: yData.map(v => Math.max(20, v * 1.5)), // Dynamic sizing
            color: ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#9b59b6'],
            opacity: 0.8,
            line: { color: '#fff', width: 2 }
        },
        text: labels.map((l, i) => `${l}: ${yData[i]}%`),
        hovertemplate: '<b>%{x}</b><br>%{text}<extra></extra>',
        type: 'scatter'
    }];

    const layout = {
        title: { text: 'Microbial Kingdom Distribution', font: { size: 18 } },
        xaxis: { title: 'Kingdom Type' },
        yaxis: { title: 'Relative Abundance (%)', range: [0, 100] },
        hovermode: 'closest',
        margin: { t: 60, b: 60, l: 70, r: 40 },
        plot_bgcolor: 'rgba(0,0,0,0)',
        paper_bgcolor: 'rgba(0,0,0,0)'
    };

    Plotly.newPlot(element, data, layout, { responsive: true, displayModeBar: false });
}

// 3. Family Distribution (Sankey - using Plotly)
// Current implementation assumes data is [Bacteroidaceae, Lachnospiraceae, Ruminococcaceae, Faecalibacterium, Prevotellaceae, Others]
function createFamilyDistributionSankey(divId, dataValues) {
    const element = document.getElementById(divId);
    if (!element) return;

    dataValues = safeParse(dataValues);

    // Simplification: Static mapping for Demo if detailed structure isn't provided
    // Ideally, we'd want hierarchy data. Let's map flat values to sankey flow.
    // Phyla (Firmicutes, Bacteroidetes, etc.) -> Families

    // Fallback if we just have family percentages
    // Let's assume standard hierarchy:
    // Bacteroidetes -> Bacteroidaceae, Prevotellaceae
    // Firmicutes -> Lachnospiraceae, Ruminococcaceae, Faecalibacterium
    // Others -> Others

    // Values: [Bacteroidaceae, Lachnospiraceae, Ruminococcaceae, Faecalibacterium, Prevotellaceae, Others] (based on chart usage implies order)
    // Actually template csv has [15, 25, 35, 25]... wait, the chart usage in old JS was:
    // labels: ['Bacteroidaceae', 'Lachnospiraceae', 'Ruminococcaceae', 'Faecalibacterium', 'Prevotellaceae', 'Others'],
    // data: [28, 22, 18, 15, 10, 7]
    // So let's map input array to these.

    const values = dataValues || [10, 10, 10, 10, 10, 50];

    const data = [{
        type: 'sankey',
        orientation: 'h',
        node: {
            pad: 15,
            thickness: 20,
            line: { color: 'white', width: 1 },
            label: [
                'Bacteroidetes', 'Firmicutes', 'Others',
                'Bacteroidaceae', 'Prevotellaceae',
                'Lachnospiraceae', 'Ruminococcaceae', 'Faecalibacterium',
                'Other Families'
            ],
            color: ['#3498db', '#2ecc71', '#95a5a6', '#5dade2', '#85c1e9', '#58d68d', '#73c6b6', '#7dcea0', '#bdc3c7']
        },
        link: {
            source: [0, 0, 1, 1, 1, 2],
            target: [3, 4, 5, 6, 7, 8],
            value: [
                values[0] || 5, values[4] || 5, // Bacteroidetes children
                values[1] || 5, values[2] || 5, values[3] || 5, // Firmicutes children
                values[5] || 5 // Others children
            ]
        }
    }];

    const layout = {
        title: { text: 'Taxonomic Family Distribution', font: { size: 18 } },
        margin: { t: 40, b: 40, l: 40, r: 40 }
    };

    Plotly.newPlot(element, data, layout, { responsive: true, displayModeBar: false });
}


// 5. Beneficial vs Harmful
function createBarChart(canvasId, dataValues, labels, referenceValues = null, title = '') {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    dataValues = safeParse(dataValues);
    labels = safeParse(labels);
    referenceValues = referenceValues ? safeParse(referenceValues) : null;

    const datasets = [{
        label: 'Your Level',
        data: dataValues,
        backgroundColor: COLORS.primary,
        borderColor: COLORS.good,
        borderWidth: 1
    }];

    if (referenceValues) {
        datasets.push({
            label: 'Reference Max',
            data: referenceValues,
            backgroundColor: 'rgba(149, 165, 166, 0.5)',
            borderWidth: 1
        });
    }

    new Chart(ctx, {
        type: 'bar',
        data: { labels: labels, datasets: datasets },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            indexAxis: 'y',
            plugins: { title: { display: !!title, text: title } }
        }
    });
}

// 6. Ratios (Donut/Stacked Bar preferrable, but simple bar for now)
function createRatioChart(canvasId, values, labels) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    values = safeParse(values);

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Ratio Component',
                data: values, // [Value1, Value2]
                backgroundColor: [COLORS.good, COLORS.moderate]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: { y: { beginAtZero: true, stacked: true }, x: { stacked: true } }
        }
    });
}

// 7. Combined SCFA
function createCombinedSCFAChart(canvasId, acetate, propionate, butyrate) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    acetate = safeParse(acetate);
    propionate = safeParse(propionate);
    butyrate = safeParse(butyrate);

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
            datasets: [
                { label: 'Acetate', data: acetate, borderColor: COLORS.good, fill: false },
                { label: 'Propionate', data: propionate, borderColor: COLORS.primary, fill: false },
                { label: 'Butyrate', data: butyrate, borderColor: COLORS.tertiary, fill: false }
            ]
        },
        options: { responsive: true, maintainAspectRatio: false }
    });
}

// 8. Combined Vitamin
function createCombinedVitaminChart(canvasId, dataObj) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    // expects dataObj to have keys like vitaminB1Chart_data
    const vitamins = ['B1', 'B2', 'B3', 'B5', 'B6', 'B7', 'B9', 'B12', 'C', 'K2'];
    // Extract last value from checking arrays of 4 weeks implies current status
    // Or just average? Let's take the last value (Week 4)
    const values = vitamins.map(v => {
        const d = safeParse(dataObj[`vitamin${v}Chart_data`]);
        return Array.isArray(d) ? d[d.length - 1] : 0;
    });

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: vitamins,
            datasets: [{
                label: 'Production Level',
                data: values,
                backgroundColor: values.map(v => v > 70 ? COLORS.excellent : (v > 50 ? COLORS.good : COLORS.poor))
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: { y: { beginAtZero: true, max: 100 } }
        }
    });
}
// 9. Taxonomy Sankey Chart (Kingdom → Phylum → Family)
function createTaxonomySankeyChart(divId, sankeyData) {
    const element = document.getElementById(divId);
    if (!element) return;

    // Parse CSV data if it's a string
    let parsedData = sankeyData;
    if (typeof sankeyData === 'string') {
        try {
            // Parse CSV format
            const lines = sankeyData.trim().split('\n');
            const headers = lines[0].split(',');
            parsedData = lines.slice(1).map(line => {
                const values = line.split(',');
                const obj = {};
                headers.forEach((h, i) => obj[h.trim()] = values[i] ? values[i].trim() : '');
                return obj;
            });
        } catch (e) {
            console.warn('Failed to parse Sankey CSV data:', e);
            return;
        }
    }

    if (!parsedData || parsedData.length === 0) return;

    // Define kingdom colors
    const kingdomColors = {
        'Bacteria': '#2ecc71',
        'Eukaryota': '#9b59b6',
        'Viruses': '#e74c3c',
        'Archaea': '#3498db'
    };

    // Build nodes and links for Sankey
    const nodeMap = new Map();
    const links = [];
    let nodeIndex = 0;

    // Aggregate data by Kingdom → Phylum → Family
    const aggregated = {};
    parsedData.forEach(row => {
        const kingdom = row.Kingdom || 'Unknown';
        const phylum = row.Phylum || 'Unknown';
        const family = row.Family || 'Unknown';
        const count = parseFloat(row.Count) || parseFloat(row.Total) || 1;

        if (!aggregated[kingdom]) aggregated[kingdom] = {};
        if (!aggregated[kingdom][phylum]) aggregated[kingdom][phylum] = {};
        if (!aggregated[kingdom][phylum][family]) aggregated[kingdom][phylum][family] = 0;
        aggregated[kingdom][phylum][family] += count;
    });

    // Create nodes
    const nodes = [];
    const nodeColors = [];

    // Add kingdom nodes first
    Object.keys(aggregated).forEach(kingdom => {
        if (!nodeMap.has(kingdom)) {
            nodeMap.set(kingdom, nodeIndex++);
            nodes.push(kingdom);
            nodeColors.push(kingdomColors[kingdom] || '#95a5a6');
        }
    });

    // Add phylum nodes
    Object.entries(aggregated).forEach(([kingdom, phyla]) => {
        Object.keys(phyla).forEach(phylum => {
            const phylumKey = `${kingdom}_${phylum}`;
            if (!nodeMap.has(phylumKey)) {
                nodeMap.set(phylumKey, nodeIndex++);
                nodes.push(phylum);
                // Use lighter version of kingdom color
                const baseColor = kingdomColors[kingdom] || '#95a5a6';
                nodeColors.push(baseColor + 'cc');
            }
        });
    });

    // Add family nodes (top 15 per phylum to avoid clutter)
    Object.entries(aggregated).forEach(([kingdom, phyla]) => {
        Object.entries(phyla).forEach(([phylum, families]) => {
            const sortedFamilies = Object.entries(families)
                .sort((a, b) => b[1] - a[1])
                .slice(0, 8);

            sortedFamilies.forEach(([family]) => {
                const familyKey = `${kingdom}_${phylum}_${family}`;
                if (!nodeMap.has(familyKey)) {
                    nodeMap.set(familyKey, nodeIndex++);
                    nodes.push(family);
                    const baseColor = kingdomColors[kingdom] || '#95a5a6';
                    nodeColors.push(baseColor + '99');
                }
            });
        });
    });

    // Create links
    Object.entries(aggregated).forEach(([kingdom, phyla]) => {
        Object.entries(phyla).forEach(([phylum, families]) => {
            const phylumKey = `${kingdom}_${phylum}`;
            const phylumTotal = Object.values(families).reduce((a, b) => a + b, 0);

            // Kingdom → Phylum link
            links.push({
                source: nodeMap.get(kingdom),
                target: nodeMap.get(phylumKey),
                value: phylumTotal
            });

            // Phylum → Family links (top families only)
            const sortedFamilies = Object.entries(families)
                .sort((a, b) => b[1] - a[1])
                .slice(0, 8);

            sortedFamilies.forEach(([family, count]) => {
                const familyKey = `${kingdom}_${phylum}_${family}`;
                if (nodeMap.has(familyKey)) {
                    links.push({
                        source: nodeMap.get(phylumKey),
                        target: nodeMap.get(familyKey),
                        value: count
                    });
                }
            });
        });
    });

    const data = [{
        type: 'sankey',
        orientation: 'h',
        node: {
            pad: 15,
            thickness: 20,
            line: { color: 'white', width: 1 },
            label: nodes,
            color: nodeColors
        },
        link: {
            source: links.map(l => l.source),
            target: links.map(l => l.target),
            value: links.map(l => l.value)
        }
    }];

    const layout = {
        title: { text: 'Taxonomic Distribution Flow (Kingdom → Phylum → Family)', font: { size: 16 } },
        margin: { t: 50, b: 30, l: 20, r: 20 },
        height: 500
    };

    Plotly.newPlot(element, data, layout, { responsive: true, displayModeBar: false });
}

// Main Initialization Function
function initializeAllCharts(data) {
    console.log("Initializing charts with data:", data);

    try {
        // Diversity Indices - Only create if data exists
        if (data.rychIndexChart_data) createAlphaBetaDiversityChart('rychIndexChart', (safeParse(data.rychIndexChart_data) || [0])[0], 'RYCH Index', [0, 300]);
        if (data.shannonIndexChart_data) createAlphaBetaDiversityChart('shannonIndexChart', (safeParse(data.shannonIndexChart_data) || [0])[0], 'Shannon Index', [0, 5]);
        if (data.simpsonIndexChart_data) createAlphaBetaDiversityChart('simpsonIndexChart', (safeParse(data.simpsonIndexChart_data) || [0])[0], 'Simpson Index', [0, 1]);
        if (data.evennessIndexChart_data) createAlphaBetaDiversityChart('evennessIndexChart', (safeParse(data.evennessIndexChart_data) || [0])[0], 'Evenness Index', [0, 1]);

        // 2. Kingdom
        createKingdomDistributionChart('kingdomDistributionChart', data.kingdomDistributionChart_data);

        // 3. Family
        createFamilyDistributionSankey('familyDistributionChart', data.familyDistributionChart_data);



        // 5. Beneficial vs Harmful (Pathogens)
        createBarChart('beneficialHarmfulChart',
            data.beneficialHarmfulChart_data,
            data.beneficialHarmfulChart_labels,
            "[3, 1, 0, 0, 1]", // Mock max allowed
            "Pathogen Levels");

        // Keystone
        createBarChart('keystoneChart',
            data.keystoneChart_data,
            "['Akkermansia', 'Faecalibacterium', 'Bifidobacterium', 'Lactobacillus', 'Roseburia']",
            null, "Keystone Species");

        // 6. Ratios
        createRatioChart('ratioFBChart', data.ratioFBChart_data, ['Firmicutes', 'Bacteroidetes']);
        createRatioChart('ratioPAChart', data.ratioPAChart_data, ['Proteobacteria', 'Actinobacteria']);
        createRatioChart('ratioPBChart', data.ratioPBChart_data, ['Prevotella', 'Bacteroides']);

        // 7. SCFA
        createCombinedSCFAChart('combinedSCFAChart', data.acetateChart_data, data.propionateChart_data, data.butyrateChart_data);

        // 8. Vitamin
        createCombinedVitaminChart('combinedVitaminChart', data);

    } catch (e) {
        console.error("Error initializing charts:", e);
    }
}

// Update Report Text Fields
function updateReportWithData(dataMap) {
    if (!dataMap) return;

    // Normalize keys to support case-insensitive matching if needed
    // But for now assume dataMap has correct keys from backend

    for (const [key, value] of Object.entries(dataMap)) {
        // Look for literal matches
        let elements = document.querySelectorAll(`[data-field="${key}"]`);
        elements.forEach(el => el.textContent = value);

        // Also try lowercase matching if no exact match?
        // Let's stick to exact for now to avoid side effects
    }

    // Specific handlers
    if (dataMap['PatientName']) {
        const titleElement = document.getElementById('welcome-title');
        if (titleElement) {
            const gender = dataMap['Gender'] || '';
            if (gender.toLowerCase().includes('female') || gender.toLowerCase() === 'f') {
                titleElement.textContent = 'Ms.';
            } else if (gender.toLowerCase().includes('male') || gender.toLowerCase() === 'm') {
                titleElement.textContent = 'Mr.';
            }
        }
    }
}
