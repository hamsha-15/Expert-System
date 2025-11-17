import streamlit as st
import clips
import logging

# Setup working environment
logging.basicConfig(level=15,format='%(message)s')

env = clips.Environment()
router = clips.loggingRouter()
env.add_router(router)

#input
name = st.text_input("Enter your name")

#knowledge base
env.build('(deftemplate result (slot name))')
#add facts to working memory
env.assert_string(f'(result (name "{name}"))')
#inference
env.run()

#output
result = []
for fact in env.facts():
    if fact.template.name == 'result':
        results.append(fact['name']) #Why asset the fact?
        
st.write(results[0],"output")