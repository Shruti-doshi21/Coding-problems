# #problem 1: copy a file from cwd to a folder backup
import shutil
shutil.copy("intro.py", "backup/intro.py")

# #problem 2: copy a file preserving metadata
import shutil
shutil.copy2("test_unittest_pytest.py", "backup/test_unittest_pytest.py")

# #problem 3: copy a folder into a new folder
import shutil

shutil.copytree("backup", "project_backup")  

#problem 4: moves a file from one folder to another 
import shutil

shutil.move("backup/intro.py", "project_backup/intro.py")

#problem 5: remove a directory
import shutil
shutil.rmtree("backup")

#problem 6: check disk usage
import shutil
usage = shutil.disk_usage("/")
print("Total", usage.total)
print("Free", usage.free)
print("Used", usage.used)

