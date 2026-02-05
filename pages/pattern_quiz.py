"""
Pattern Quiz View - Modernized chart pattern identification game
"""
import streamlit as st
import random
import json
import os
from PIL import Image
import base64

def show_pattern_quiz():
    """Display the pattern identification quiz"""
    
    st.markdown('<p class="main-header">🔍 Pattern Quiz</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Test your chart pattern recognition skills</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Initialize session state
    if 'quiz_score' not in st.session_state:
        st.session_state.quiz_score = 0
        st.session_state.quiz_total = 0
        st.session_state.current_pattern = None
        st.session_state.options = []
        st.session_state.answered = False
        st.session_state.feedback = None
    
    # Pattern database (placeholder - would load from JSON)
    patterns = [
        {"name": "Head and Shoulders", "type": "Reversal", "description": "Three peaks with middle highest"},
        {"name": "Double Top", "type": "Reversal", "description": "Two similar highs forming resistance"},
        {"name": "Double Bottom", "type": "Reversal", "description": "Two similar lows forming support"},
        {"name": "Ascending Triangle", "type": "Continuation", "description": "Flat top, rising bottom"},
        {"name": "Descending Triangle", "type": "Continuation", "description": "Flat bottom, falling top"},
        {"name": "Symmetrical Triangle", "type": "Continuation", "description": "Converging trendlines"},
        {"name": "Flag", "type": "Continuation", "description": "Small rectangular consolidation"},
        {"name": "Pennant", "type": "Continuation", "description": "Small symmetrical triangle"},
    ]
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        st.markdown("### Score")
        st.metric("Correct", st.session_state.quiz_score)
        st.metric("Total", st.session_state.quiz_total)
        if st.session_state.quiz_total > 0:
            accuracy = (st.session_state.quiz_score / st.session_state.quiz_total) * 100
            st.progress(accuracy / 100)
            st.caption(f"{accuracy:.1f}% accuracy")
        
        if st.button("🔄 New Question", type="primary", use_container_width=True):
            st.session_state.answered = False
            st.session_state.feedback = None
            st.rerun()
    
    with col1:
        # Generate new question if needed
        if st.session_state.current_pattern is None or not st.session_state.answered:
            if st.session_state.current_pattern is None:
                st.session_state.current_pattern = random.choice(patterns)
                # Generate options
                other_patterns = [p for p in patterns if p != st.session_state.current_pattern]
                wrong_options = random.sample(other_patterns, 3)
                options = [st.session_state.current_pattern] + wrong_options
                random.shuffle(options)
                st.session_state.options = options
        
        # Display chart placeholder
        st.markdown("### Identify this pattern:")
        
        # Pattern visualization placeholder
        pattern_name = st.session_state.current_pattern['name']
        
        # Create a simple visualization based on pattern type
        chart_container = st.container()
        with chart_container:
            # Placeholder for actual chart image
            st.info(f"📊 Chart: {pattern_name} (Image would load here)")
            
            # Show pattern description after answering
            if st.session_state.answered:
                with st.expander("Pattern Details", expanded=True):
                    st.write(f"**Type:** {st.session_state.current_pattern['type']}")
                    st.write(f"**Description:** {st.session_state.current_pattern['description']}")
        
        st.markdown("---")
        
        # Answer buttons
        if not st.session_state.answered:
            st.markdown("### Select the pattern:")
            
            cols = st.columns(2)
            for idx, option in enumerate(st.session_state.options):
                with cols[idx % 2]:
                    if st.button(
                        option['name'],
                        key=f"option_{idx}",
                        use_container_width=True,
                        type="secondary"
                    ):
                        st.session_state.answered = True
                        st.session_state.quiz_total += 1
                        
                        if option['name'] == st.session_state.current_pattern['name']:
                            st.session_state.quiz_score += 1
                            st.session_state.feedback = ("correct", f"✅ Correct! It's {option['name']}")
                        else:
                            st.session_state.feedback = ("wrong", f"❌ Wrong! It was {st.session_state.current_pattern['name']}")
                        
                        st.rerun()
        
        else:
            # Show feedback
            if st.session_state.feedback:
                status, message = st.session_state.feedback
                if status == "correct":
                    st.success(message)
                else:
                    st.error(message)
            
            if st.button("Next Question →", type="primary"):
                st.session_state.current_pattern = None
                st.session_state.answered = False
                st.session_state.feedback = None
                st.rerun()
    
    # Study mode section
    st.markdown("---")
    st.markdown("### 📚 Study Mode")
    
    with st.expander("View All Patterns"):
        pattern_df_data = []
        for p in patterns:
            pattern_df_data.append({
                "Pattern": p['name'],
                "Type": p['type'],
                "Description": p['description']
            })
        
        import pandas as pd
        st.dataframe(
            pd.DataFrame(pattern_df_data),
            use_container_width=True,
            hide_index=True
        )
