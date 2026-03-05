import streamlit as st
from crewai import Agent, Task, Crew
import os

# Set page config
st.set_page_config(
    page_title="CrewAI Streamlit App",
    page_icon="🤖",
    layout="wide"
)

# Title and description
st.title("🤖 CrewAI Streamlit App")
st.markdown("This app demonstrates CrewAI agents working together to complete tasks.")

# Sidebar for configuration
st.sidebar.header("Configuration")

# API Key input
api_key = st.sidebar.text_input("OpenAI API Key", type="password", help="Enter your OpenAI API key")
if api_key:
    os.environ["OPENAI_API_KEY"] = api_key

# Model selection
model = st.sidebar.selectbox(
    "Select Model",
    ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo"],
    help="Choose the OpenAI model to use"
)

# Temperature setting
temperature = st.sidebar.slider(
    "Temperature",
    0.0, 1.0, 0.7,
    help="Controls randomness: lower values for more focused responses"
)

# Main content area
st.header("Task Configuration")

# Task input
task_description = st.text_area(
    "Task Description",
    value="Research the latest developments in artificial intelligence and write a comprehensive report.",
    height=150,
    help="Describe the task you want the crew to perform"
)

# Agent configuration
st.subheader("Agent Configuration")

col1, col2 = st.columns(2)

with col1:
    researcher_name = st.text_input("Researcher Name", value="Senior Researcher")
    researcher_role = st.text_input("Researcher Role", value="Senior Research Analyst")
    researcher_goal = st.text_area("Researcher Goal", value="Find and analyze the latest AI developments", height=80)
    researcher_backstory = st.text_area("Researcher Backstory", value="Expert in AI research with 10 years of experience", height=80)

with col2:
    writer_name = st.text_input("Writer Name", value="Content Writer")
    writer_role = st.text_input("Writer Role", value="Professional Content Writer")
    writer_goal = st.text_area("Writer Goal", value="Create a comprehensive and engaging report", height=80)
    writer_backstory = st.text_area("Writer Backstory", value="Award-winning writer specializing in technology", height=80)

# Create agents function
def create_agents():
    """Create the research and writing agents"""
    researcher = Agent(
        role=researcher_role,
        goal=researcher_goal,
        backstory=researcher_backstory,
        verbose=True,
        allow_delegation=False,
        llm=model,
        temperature=temperature
    )
    
    writer = Agent(
        role=writer_role,
        goal=writer_goal,
        backstory=writer_backstory,
        verbose=True,
        allow_delegation=False,
        llm=model,
        temperature=temperature
    )
    
    return researcher, writer

# Create tasks function
def create_tasks(researcher, writer):
    """Create the research and writing tasks"""
    research_task = Task(
        description=task_description,
        agent=researcher,
        expected_output="Detailed research findings with key insights and data points"
    )
    
    write_task = Task(
        description="Write a comprehensive report based on the research findings",
        agent=writer,
        expected_output="Well-structured, engaging report with proper formatting"
    )
    
    return research_task, write_task

# Run button
if st.button("🚀 Run Crew"):
    if not api_key:
        st.error("Please enter your OpenAI API key in the sidebar")
    else:
        try:
            with st.spinner("Creating agents and running crew..."):
                # Create agents
                researcher, writer = create_agents()
                
                # Create tasks
                research_task, write_task = create_tasks(researcher, writer)
                
                # Create crew
                crew = Crew(
                    agents=[researcher, writer],
                    tasks=[research_task, write_task],
                    verbose=True
                )
                
                # Execute the crew
                result = crew.kickoff()
                
                # Display results
                st.success("✅ Crew execution completed!")
                st.subheader("Results")
                st.write(result)
                
        except Exception as e:
            st.error(f"❌ Error occurred: {str(e)}")

# Example usage section
st.markdown("---")
st.header("Example Usage")

st.markdown("""
**Example Task:** "Research the latest developments in artificial intelligence and write a comprehensive report."

**Agents:**
- **Researcher:** Finds and analyzes the latest AI developments
- **Writer:** Creates a comprehensive and engaging report

**To use this app:**
1. Enter your OpenAI API key in the sidebar
2. Configure the agents and task as needed
3. Click "Run Crew" to start the execution
4. View the results in the output section
""")

# Footer
st.markdown("---")
st.markdown("Built with [Streamlit](https://streamlit.io) and [CrewAI](https://crewai.com)")