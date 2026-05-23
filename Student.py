class Student:
    """
    Student class representing a student with private attributes
    """
    def __init__(self, student_id, name, department):
        """
        Initialize Student object with private attributes
        
        Args:
            student_id: Unique identifier for the student
            name: Full name of the student
            department: The department of the student
        """
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = False  # Default: not enrolled
        
        StudentDatabase.add_student(self)
    
    
    def get_student_id(self):
        """Get student ID"""
        return self.__student_id
    
    def get_name(self):
        """Get student name"""
        return self.__name
    
    def get_department(self):
        """Get student department"""
        return self.__department
    
    def get_enrollment_status(self):
        """Get enrollment status"""
        return self.__is_enrolled
    
    def enroll_student(self):
        """
        Enroll the student if not already enrolled
        
        Returns:
            bool: True if enrollment successful, False if already enrolled
        """
        if not self.__is_enrolled:
            self.__is_enrolled = True
            return True
        return False
    
    def drop_student(self):
        """
        Drop the student if currently enrolled
        
        Returns:
            bool: True if drop successful, False if not enrolled
        """
        if self.__is_enrolled:
            self.__is_enrolled = False
            return True
        return False
    
    def view_student_info(self):
        """Display all student information"""
        print("\n" + "="*50)
        print("STUDENT INFORMATION")
        print("="*50)
        print(f"Student ID: {self.__student_id}")
        print(f"Name: {self.__name}")
        print(f"Department: {self.__department}")
        print(f"Enrollment Status: {'Enrolled' if self.__is_enrolled else 'Not Enrolled'}")
        print("="*50)


class StudentDatabase:
    """
    StudentDatabase class to manage all student records
    """
    student_list = []  # Class attribute to store all students
    
    @classmethod
    def add_student(cls, student):
        """
        Add a student object to the student list
        
        Args:
            student: Student object to be added
        """
        cls.student_list.append(student)
    
    @classmethod
    def find_student_by_id(cls, student_id):
        """
        Find a student by their ID
        
        Args:
            student_id: ID to search for
            
        Returns:
            Student object if found, None otherwise
        """
        for student in cls.student_list:
            if student.get_student_id() == student_id:
                return student
        return None
    
    @classmethod
    def view_all_students(cls):
        """Display all students in the database"""
        if not cls.student_list:
            print("\n" + "="*50)
            print("No students in the database.")
            print("="*50)
        else:
            print("\n" + "="*50)
            print("ALL STUDENTS IN DATABASE")
            print("="*50)
            for student in cls.student_list:
                student.view_student_info()


def main():
    """
    Main function to run the menu-driven system
    """
    print("\n" + "="*50)
    print("STUDENT DATABASE MANAGEMENT SYSTEM")
    print("="*50)
    
    # Manually initialize some student objects
    student1 = Student("S001", "John Doe", "Computer Science")
    student2 = Student("S002", "Jane Smith", "Electrical Engineering")
    student3 = Student("S003", "Mike Johnson", "Mechanical Engineering")
    
    print("\nInitial students have been added to the database.")
    
    while True:
        # Display menu
        print("\n" + "="*50)
        print("MAIN MENU")
        print("="*50)
        print("1. View All Students")
        print("2. Enroll Student")
        print("3. Drop Student")
        print("4. Exit")
        print("="*50)
        
        
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == "1":
                # View all students
                StudentDatabase.view_all_students()
            
            elif choice == "2":
                # Enroll student
                student_id = input("Enter Student ID to enroll: ").strip()
                student = StudentDatabase.find_student_by_id(student_id)
                
                if student is None:
                    print(f"\nError: Student with ID '{student_id}' not found!")
                else:
                    if student.enroll_student():
                        print(f"\nSuccess! Student {student.get_name()} (ID: {student_id}) has been enrolled.")
                    else:
                        print(f"\nError: Student {student.get_name()} (ID: {student_id}) is already enrolled!")
            
            elif choice == "3":
                
                student_id = input("Enter Student ID to drop: ").strip()
                student = StudentDatabase.find_student_by_id(student_id)
                
                if student is None:
                    print(f"\nError: Student with ID '{student_id}' not found!")
                else:
                    if student.drop_student():
                        print(f"\nSuccess! Student {student.get_name()} (ID: {student_id}) has been dropped.")
                    else:
                        print(f"\nError: Student {student.get_name()} (ID: {student_id}) is not currently enrolled!")
            
            elif choice == "4":
                # Exit
                print("\nThank you for using Student Database Management System!")
                print("Goodbye!")
                break
            
            else:
                print("\nError: Invalid choice! Please enter a number between 1 and 4.")
        
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            print("Please try again.")



if __name__ == "__main__":
    main()