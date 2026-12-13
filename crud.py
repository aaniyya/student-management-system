import streamlit as st
import pandas as pd
from db import get_connection

st.set_page_config(
    page_title='SMS',
    layout='wide'
)
st.title('Student Management System', text_alignment='center')

def show_student():
    st.header('Show Students')
    if st.button('Show Students'):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute('select * from students')
        result = cursor.fetchall()
        columns = [column[0] for column in cursor.description]
        df = pd.DataFrame(result, columns=columns)
        st.dataframe(df)
        cursor.close()
        connection.close()

def add_student():
    st.header('Add Student:')
    add_name = st.text_input('Student Name -', key='add_name')
    add_email = st.text_input('Student Email -', key='add_email')
    add_age = st.number_input('Student Age -', min_value=1, max_value=100, value=18, key='add_age')
    add_course = st.text_input('Student Course -', key='add_course')
    if st.button('Add Student'):
        if add_name == '' or add_email == '' or add_course == '':
            st.warning('Please fill all the required details!')
        else:
            connection = get_connection()
            cursor = connection.cursor()
            query = 'insert into students (name,age,email,course) values (%s,%s,%s,%s)'
            value = (add_name, add_age, add_email, add_course)
            cursor.execute(query,value)
            connection.commit()
            cursor.close()
            connection.close()
            st.success('Student Added Successfully!')

def update_student():
    st.header('Update Student')
    update_name = st.text_input('Student Name -', key='update_name')
    update_email = st.text_input('Student Email -', key='update_email')
    update_age = st.number_input('Student Age -', min_value=0, value=0, key='update_age')
    update_course = st.text_input('Student course -', key='update_course')
    update_id = st.number_input('Student ID -', min_value=0, value=0, key='update_id')
    if st.button('Update Student'):
        if update_name == '' or update_email == '' or update_course == '' or update_age == 0 or update_id == 0:
            st.warning('Please fill all the required details!')
        else:
            connection = get_connection()
            cursor = connection.cursor()
            query = 'update students set name = %s, email = %s, age = %s, course = %s where id = %s'
            value = (update_name, update_email, update_age, update_course, update_id)
            cursor.execute(query,value)
            if cursor.rowcount == 0:
                st.warning('ID not found! Please enter valid ID.')
            else:
                st.success('Student Updated Successfully!')
            connection.commit()
            cursor.close()
            connection.close()

def delete_student():
    st.header('Delete Student')
    delete_id = st.number_input('Student ID -', min_value=0, value=0, key='delete_id')
    if st.button('Delete student'):
        if delete_id == 0:
            st.warning('Please enter ID!')
        else:
            connection = get_connection()
            cursor = connection.cursor()
            query = 'delete from students where id = %s'
            value = (delete_id,)
            cursor.execute(query,value)
            if cursor.rowcount == 0:
                st.warning('ID not found! Please enter valid ID.')
            else:
                st.success('Student Deleted Successfully!')
            connection.commit()
            cursor.close()
            connection.close()

choice = st.sidebar.selectbox(
    'Choose Operation',
    ['None', 'Add Student', 'Show Students', 'Update Student', 'Delete Student']
)

if choice == 'Add Student':
    add_student()
elif choice == 'Show Students':
    show_student()
elif choice == 'Update Student':
    update_student()
elif choice == 'Delete Student':
    delete_student()
elif choice == 'None':
    st.warning('Please select an operation!')