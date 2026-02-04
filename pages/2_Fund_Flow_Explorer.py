import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import networkx as nx
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from utils.translations import get_text
from utils.graph_generator import GraphGenerator

st.set_page_config(
    page_title="Fund Flow Explorer - BlockGuard",
    page_icon="🔍",
    layout="wide"
)

# Language selector
if 'language' not in st.session_state:
    st.session_state.language = 'en'

st.sidebar.selectbox(
    "Language / 语言",
    options=['en', 'zh'],
    format_func=lambda x: "English" if x == 'en' else "中文",
    key='language'
)

st.title(get_text("fund_flow_title", st.session_state.language))
st.markdown(get_text("fund_flow_subtitle", st.session_state.language))

# Control panel
st.subheader(get_text("graph_controls", st.session_state.language))

col1, col2, col3, col4 = st.columns(4)

with col1:
    root_address = st.text_input(
        get_text("root_address", st.session_state.language),
        value="0x742d35cc6639c5532fea3ad7f3a8b9c1e3c41234",
        help=get_text("root_address_help", st.session_state.language)
    )

with col2:
    depth = st.slider(
        get_text("exploration_depth", st.session_state.language),
        min_value=1,
        max_value=5,
        value=3,
        help=get_text("depth_help", st.session_state.language)
    )

with col3:
    min_amount = st.number_input(
        get_text("min_transaction_amount", st.session_state.language),
        min_value=0.0,
        value=1000.0,
        step=100.0,
        format="%.2f",
        help=get_text("min_amount_help", st.session_state.language)
    )

with col4:
    time_window = st.selectbox(
        get_text("time_window", st.session_state.language),
        options=[1, 7, 30, 90],
        format_func=lambda x: f"{x} {get_text('days', st.session_state.language)}",
        index=2
    )

# Analysis controls
col1, col2 = st.columns([2, 1])

with col1:
    analysis_type = st.selectbox(
        get_text("analysis_type", st.session_state.language),
        options=["forward_trace", "backward_trace", "bidirectional"],
        format_func=lambda x: get_text(x, st.session_state.language)
    )

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    generate_graph = st.button(get_text("generate_graph", st.session_state.language), type="primary")

if generate_graph:
    # Initialize graph generator
    graph_gen = GraphGenerator()
    
    # Generate fund flow graph
    with st.spinner(get_text("generating_graph", st.session_state.language)):
        G, pos, edge_trace, node_trace = graph_gen.generate_fund_flow_graph(
            root_address, depth, min_amount, time_window, analysis_type
        )
    
    # Display graph metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(get_text("total_addresses", st.session_state.language), len(G.nodes()))
    
    with col2:
        st.metric(get_text("total_transactions", st.session_state.language), len(G.edges()))
    
    with col3:
        total_volume = sum([G.edges[edge]['amount'] for edge in G.edges()])
        st.metric(get_text("total_volume", st.session_state.language), f"${total_volume:,.2f}")
    
    with col4:
        high_risk_nodes = len([n for n in G.nodes() if G.nodes[n].get('risk_score', 0) >= 70])
        st.metric(get_text("high_risk_nodes", st.session_state.language), high_risk_nodes)
    
    # Interactive graph visualization
    st.subheader(get_text("fund_flow_visualization", st.session_state.language))
    
    fig = go.Figure(data=[edge_trace, node_trace],
                    layout=go.Layout(
                        title=get_text("interactive_fund_flow", st.session_state.language),
                        titlefont_size=16,
                        showlegend=False,
                        hovermode='closest',
                        margin=dict(b=20,l=5,r=5,t=40),
                        annotations=[ dict(
                            text=get_text("graph_description", st.session_state.language),
                            showarrow=False,
                            xref="paper", yref="paper",
                            x=0.005, y=-0.002,
                            xanchor="left", yanchor="bottom",
                            font=dict(color="#888", size=12)
                        )],
                        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                        height=600
                    ))
    
    # Graph export options
    col1, col2 = st.columns([3, 1])
    with col2:
        export_format = st.selectbox(
            get_text("export_format", st.session_state.language),
            options=["png", "svg", "html"],
            format_func=lambda x: x.upper()
        )
    
    # Configure plotly with export options
    config = {
        'toImageButtonOptions': {
            'format': export_format if export_format != 'html' else 'png',
            'filename': f'blockguard_fund_flow_{root_address[:10]}',
            'height': 800,
            'width': 1200,
            'scale': 2
        },
        'displayModeBar': True,
        'displaylogo': False,
        'modeBarButtonsToAdd': ['downloadImage']
    }
    
    st.plotly_chart(fig, use_container_width=True, config=config)
    
    # Export HTML button
    if export_format == 'html':
        import plotly
        html_str = plotly.io.to_html(fig, include_plotlyjs='cdn')
        st.download_button(
            label=get_text("download_html", st.session_state.language),
            data=html_str,
            file_name=f'blockguard_fund_flow_{root_address[:10]}.html',
            mime='text/html'
        )
    
    # Detailed transaction table
    st.subheader(get_text("transaction_details", st.session_state.language))
    
    # Create transaction dataframe
    transactions = []
    for edge in G.edges(data=True):
        source, target, data = edge
        transactions.append({
            'from': f"{source[:10]}...{source[-8:]}" if len(source) > 18 else source,
            'to': f"{target[:10]}...{target[-8:]}" if len(target) > 18 else target,
            'amount': data['amount'],
            'timestamp': data['timestamp'],
            'risk_score': data.get('risk_score', np.random.randint(0, 101)),
            'tx_hash': data.get('tx_hash', f"0x{np.random.randint(0, 16**64):064x}"),
            'chain': data.get('chain', np.random.choice(['Ethereum', 'BSC', 'Arbitrum']))
        })
    
    tx_df = pd.DataFrame(transactions)
    tx_df = tx_df.sort_values('amount', ascending=False)
    
    # Filter controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        risk_filter = st.selectbox(
            get_text("filter_by_risk", st.session_state.language),
            options=["all", "high", "medium", "low"],
            format_func=lambda x: get_text(f"filter_{x}", st.session_state.language)
        )
    
    with col2:
        chain_filter = st.selectbox(
            get_text("filter_by_chain", st.session_state.language),
            options=["all"] + list(tx_df['chain'].unique())
        )
    
    with col3:
        amount_filter = st.slider(
            get_text("min_amount_filter", st.session_state.language),
            min_value=0,
            max_value=int(tx_df['amount'].max()),
            value=0
        )
    
    # Apply filters
    filtered_df = tx_df.copy()
    
    if risk_filter != "all":
        if risk_filter == "high":
            filtered_df = filtered_df[filtered_df['risk_score'] >= 70]
        elif risk_filter == "medium":
            filtered_df = filtered_df[(filtered_df['risk_score'] >= 40) & (filtered_df['risk_score'] < 70)]
        else:  # low
            filtered_df = filtered_df[filtered_df['risk_score'] < 40]
    
    if chain_filter != "all":
        filtered_df = filtered_df[filtered_df['chain'] == chain_filter]
    
    filtered_df = filtered_df[filtered_df['amount'] >= amount_filter]
    
    # Format display
    display_df = filtered_df.copy()
    display_df['amount'] = display_df['amount'].apply(lambda x: f"${x:,.2f}")
    display_df['timestamp'] = pd.to_datetime(display_df['timestamp']).dt.strftime('%Y-%m-%d %H:%M')
    display_df['tx_hash'] = display_df['tx_hash'].apply(lambda x: f"{x[:10]}...{x[-8:]}")
    
    # Color code by risk score
    def highlight_risk(row):
        if row['risk_score'] >= 70:
            return ['background-color: #ffebee'] * len(row)
        elif row['risk_score'] >= 40:
            return ['background-color: #fff9c4'] * len(row)
        else:
            return ['background-color: #e8f5e8'] * len(row)
    
    styled_df = display_df.style.apply(highlight_risk, axis=1)
    st.dataframe(styled_df, use_container_width=True)
    
    # Risk analysis summary
    st.subheader(get_text("risk_analysis_summary", st.session_state.language))
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Risk score distribution
        risk_bins = pd.cut(tx_df['risk_score'], bins=[0, 40, 70, 100], labels=[get_text('low_risk', st.session_state.language), get_text('medium_risk', st.session_state.language), get_text('high_risk', st.session_state.language)])
        risk_counts = risk_bins.value_counts()
        
        fig_risk_dist = px.pie(
            values=risk_counts.values,
            names=risk_counts.index,
            title=get_text("transaction_risk_distribution", st.session_state.language),
            color_discrete_map={
                get_text('high_risk', st.session_state.language): '#FF4B4B',
                get_text('medium_risk', st.session_state.language): '#FFA500',
                get_text('low_risk', st.session_state.language): '#00CC66'
            }
        )
        st.plotly_chart(fig_risk_dist, use_container_width=True)
    
    with col2:
        # Volume by risk level
        risk_volume = tx_df.groupby(risk_bins)['amount'].sum().reset_index()
        
        fig_volume_risk = px.bar(
            risk_volume,
            x='risk_score',
            y='amount',
            title=get_text("volume_by_risk_level", st.session_state.language),
            labels={'amount': get_text('volume_usd', st.session_state.language), 'risk_score': get_text('risk_level', st.session_state.language)},
            color='risk_score',
            color_discrete_map={
                get_text('high_risk', st.session_state.language): '#FF4B4B',
                get_text('medium_risk', st.session_state.language): '#FFA500',
                get_text('low_risk', st.session_state.language): '#00CC66'
            }
        )
        st.plotly_chart(fig_volume_risk, use_container_width=True)
    
    # 3-Step Path Analysis (Enhanced for To-C)
    st.subheader(get_text("three_step_path_analysis", st.session_state.language))
    
    # Find all 3-step paths from root address
    three_step_paths = []
    root_nodes = [n for n in G.nodes() if G.nodes[n].get('is_root', False)]
    root_node = root_nodes[0] if root_nodes else list(G.nodes())[0]
    
    # Find paths of exactly 3 steps (4 nodes)
    for target in G.nodes():
        if target != root_node:
            try:
                for path in nx.all_simple_paths(G, source=root_node, target=target, cutoff=3):
                    if len(path) == 4:  # Exactly 3 steps
                        path_risk = np.mean([G.nodes[node].get('risk_score', 0) for node in path])
                        path_volume = sum([G.edges[path[i], path[i+1]]['amount'] for i in range(len(path)-1)])
                        
                        # Check if any node in path is high risk
                        has_high_risk = any([G.nodes[node].get('risk_score', 0) >= 70 for node in path])
                        
                        three_step_paths.append({
                            'path': path,
                            'path_str': ' → '.join([f"{addr[:8]}..." for addr in path]),
                            'length': len(path) - 1,  # Number of steps
                            'avg_risk': round(path_risk, 1),
                            'total_volume': path_volume,
                            'has_high_risk': has_high_risk,
                            'risk_level': 'High' if path_risk >= 70 else 'Medium' if path_risk >= 40 else 'Low'
                        })
            except (nx.NetworkXNoPath, nx.NodeNotFound):
                continue
    
    if three_step_paths:
        paths_df = pd.DataFrame(three_step_paths).sort_values('avg_risk', ascending=False)
        
        # Display metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total 3-Step Paths", len(three_step_paths))
        with col2:
            high_risk_paths = len([p for p in three_step_paths if p['avg_risk'] >= 70])
            st.metric("High Risk Paths", high_risk_paths)
        with col3:
            avg_path_volume = np.mean([p['total_volume'] for p in three_step_paths])
            st.metric("Avg Path Volume", f"${avg_path_volume:,.0f}")
        
        # Path selector for visualization
        st.markdown("#### Select Path to Highlight")
        selected_path_idx = st.selectbox(
            "Choose a 3-step path:",
            options=range(len(three_step_paths)),
            format_func=lambda x: f"{three_step_paths[x]['path_str']} (Risk: {three_step_paths[x]['avg_risk']}, Vol: ${three_step_paths[x]['total_volume']:,.0f})"
        )
        
        if selected_path_idx is not None:
            selected_path = three_step_paths[selected_path_idx]['path']
            
            # Create enhanced visualization with highlighted path
            fig_enhanced = go.Figure(data=[edge_trace, node_trace])
            
            # Add highlighted path edges
            path_edge_x = []
            path_edge_y = []
            for i in range(len(selected_path) - 1):
                x0, y0 = pos[selected_path[i]]
                x1, y1 = pos[selected_path[i+1]]
                path_edge_x.extend([x0, x1, None])
                path_edge_y.extend([y0, y1, None])
            
            path_edge_trace = go.Scatter(
                x=path_edge_x, y=path_edge_y,
                mode='lines',
                line=dict(width=4, color='#FF4B4B'),
                hoverinfo='none',
                name='Highlighted Path'
            )
            
            # Add highlighted path nodes
            path_node_x = [pos[node][0] for node in selected_path]
            path_node_y = [pos[node][1] for node in selected_path]
            path_node_text = [f"Step {i}: {node[:10]}...<br>Risk: {G.nodes[node].get('risk_score', 0)}" 
                             for i, node in enumerate(selected_path)]
            
            path_node_trace = go.Scatter(
                x=path_node_x, y=path_node_y,
                mode='markers+text',
                marker=dict(size=20, color='#FF4B4B', line=dict(width=3, color='white')),
                text=[f"Step {i}" for i in range(len(selected_path))],
                textposition="top center",
                hovertext=path_node_text,
                hoverinfo='text',
                name='Path Nodes'
            )
            
            fig_enhanced.add_trace(path_edge_trace)
            fig_enhanced.add_trace(path_node_trace)
            
            fig_enhanced.update_layout(
                title=f"3-Step Path Highlighted: {three_step_paths[selected_path_idx]['path_str']}",
                titlefont_size=16,
                showlegend=False,
                hovermode='closest',
                margin=dict(b=20,l=5,r=5,t=40),
                xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                height=600
            )
            
            # Export options for enhanced path visualization
            path_export_config = {
                'toImageButtonOptions': {
                    'format': export_format if export_format != 'html' else 'png',
                    'filename': f'blockguard_3step_path_{selected_path_idx}',
                    'height': 800,
                    'width': 1200,
                    'scale': 2
                },
                'displayModeBar': True,
                'displaylogo': False,
                'modeBarButtonsToAdd': ['downloadImage']
            }
            
            st.plotly_chart(fig_enhanced, use_container_width=True, config=path_export_config)
            
            # Export HTML button for 3-step path
            if export_format == 'html':
                import plotly
                path_html_str = plotly.io.to_html(fig_enhanced, include_plotlyjs='cdn')
                st.download_button(
                    label=get_text("download_html", st.session_state.language),
                    data=path_html_str,
                    file_name=f'blockguard_3step_path_{selected_path_idx}.html',
                    mime='text/html',
                    key=f'path_html_export_{selected_path_idx}'
                )
            
            # Display path details
            st.markdown("#### Path Details")
            path_details = []
            for i in range(len(selected_path) - 1):
                source = selected_path[i]
                target = selected_path[i + 1]
                edge_data = G.edges[source, target]
                
                path_details.append({
                    'Step': f"{i + 1}",
                    'From': f"{source[:10]}...{source[-8:]}",
                    'To': f"{target[:10]}...{target[-8:]}",
                    'Amount': f"${edge_data['amount']:,.2f}",
                    'Risk': G.nodes[target].get('risk_score', 0),
                    'Timestamp': edge_data.get('timestamp', 'N/A')
                })
            
            st.table(pd.DataFrame(path_details))
        
        # Show all 3-step paths table
        st.markdown("#### All 3-Step Paths")
        display_paths = paths_df[['path_str', 'avg_risk', 'risk_level', 'total_volume']].copy()
        display_paths.columns = ['Path', 'Avg Risk Score', 'Risk Level', 'Total Volume']
        display_paths['Total Volume'] = display_paths['Total Volume'].apply(lambda x: f"${x:,.0f}")
        
        # Color code by risk
        def highlight_path_risk(row):
            if row['Avg Risk Score'] >= 70:
                return ['background-color: #ffebee'] * len(row)
            elif row['Avg Risk Score'] >= 40:
                return ['background-color: #fff9c4'] * len(row)
            else:
                return ['background-color: #e8f5e8'] * len(row)
        
        styled_paths = display_paths.style.apply(highlight_path_risk, axis=1)
        st.dataframe(styled_paths, use_container_width=True)
    else:
        st.info(get_text("no_three_step_paths", st.session_state.language))
    
    # Evidence Package Generation
    st.markdown("---")
    st.subheader(get_text("evidence_package_title", st.session_state.language))
    st.markdown(get_text("evidence_package_description", st.session_state.language))
    
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button(get_text("generate_evidence_package", st.session_state.language), type="primary", use_container_width=True):
            from utils.evidence_package import EvidencePackageGenerator
            import plotly.io as pio
            import tempfile
            import os
            
            with st.spinner("Generating evidence package..."):
                # Initialize generator
                evidence_gen = EvidencePackageGenerator()
                
                # Prepare timeline data
                timeline_data = [
                    {
                        'timestamp': tx['timestamp'],
                        'description': f"Transfer ${tx['amount']:,.2f} from {tx['from'][:10]}... to {tx['to'][:10]}..."
                    }
                    for _, tx in tx_df.head(20).iterrows()
                ]
                
                # Select which graph to export
                import plotly
                if 'fig_enhanced' in locals():
                    export_fig = fig_enhanced
                    graph_html = plotly.io.to_html(fig_enhanced, include_plotlyjs='cdn', div_id='fund_flow_graph')
                else:
                    export_fig = fig
                    graph_html = plotly.io.to_html(fig, include_plotlyjs='cdn', div_id='fund_flow_graph')
                
                # Export graph as PNG
                try:
                    graph_png = evidence_gen.export_graph_image(export_fig, "fund_flow_graph.png")
                    graph_images = {"fund_flow_graph.png": graph_png}
                except Exception as e:
                    st.warning(f"Could not export graph image: {str(e)}")
                    graph_images = {}
                
                # Determine risk score and reasons
                avg_risk = int(tx_df['risk_score'].mean())
                risk_reasons = [
                    get_text("high_volume_detected", st.session_state.language) if total_volume > 100000 else None,
                    get_text("high_risk_nodes_detected", st.session_state.language) if high_risk_nodes > 0 else None,
                    get_text("suspicious_patterns", st.session_state.language) if avg_risk >= 60 else None
                ]
                risk_reasons = [r for r in risk_reasons if r is not None]
                
                if not risk_reasons:
                    risk_reasons = [get_text("normal_activity", st.session_state.language)]
                
                # Generate PDF report
                # Save graph PNG to temp file for PDF generation
                with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:
                    if graph_images:
                        tmp_file.write(graph_images["fund_flow_graph.png"])
                        tmp_graph_path = tmp_file.name
                    else:
                        tmp_graph_path = None
                
                try:
                    pdf_report = evidence_gen.generate_pdf_report(
                        address=root_address,
                        risk_score=avg_risk,
                        risk_reasons=risk_reasons,
                        transactions=tx_df,
                        graph_image_path=tmp_graph_path,
                        timeline_data=timeline_data,
                        language=st.session_state.language
                    )
                finally:
                    # Clean up temp file
                    if tmp_graph_path and os.path.exists(tmp_graph_path):
                        os.unlink(tmp_graph_path)
                
                # Generate HTML report
                html_report = evidence_gen.generate_html_report(
                    address=root_address,
                    risk_score=avg_risk,
                    risk_reasons=risk_reasons,
                    transactions=tx_df,
                    graph_html=graph_html,
                    timeline_data=timeline_data,
                    language=st.session_state.language
                )
                
                # Prepare CSV data
                csv_data = tx_df.to_csv(index=False)
                
                # Create ZIP package
                zip_data = evidence_gen.create_zip_package(
                    html_report=html_report,
                    pdf_report=pdf_report,
                    graph_images=graph_images,
                    csv_data=csv_data,
                    address=root_address
                )
                
                # Offer download
                st.download_button(
                    label=get_text("download_evidence_package", st.session_state.language),
                    data=zip_data,
                    file_name=f'blockguard_evidence_{root_address[:10]}_{datetime.now().strftime("%Y%m%d")}.zip',
                    mime='application/zip',
                    type="primary",
                    use_container_width=True
                )
                
                st.success(get_text("evidence_package_ready", st.session_state.language))

# Pre-defined scenarios
st.markdown("---")
st.subheader(get_text("predefined_scenarios", st.session_state.language))

col1, col2, col3 = st.columns(3)

with col1:
    if st.button(get_text("money_laundering_scenario", st.session_state.language)):
        st.session_state.scenario = "money_laundering"

with col2:
    if st.button(get_text("flash_loan_scenario", st.session_state.language)):
        st.session_state.scenario = "flash_loan"

with col3:
    if st.button(get_text("cross_chain_scenario", st.session_state.language)):
        st.session_state.scenario = "cross_chain"

if 'scenario' in st.session_state:
    st.info(get_text(f"{st.session_state.scenario}_description", st.session_state.language))
