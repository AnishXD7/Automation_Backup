import shutil
import datetime
import os

def backup_files(source, destination):
    today = datetime.date.today()
    backup_name = f"backup_{today}"

    backup_path = os.path.join(destination, backup_name)

    shutil.make_archive(
        base_name=backup_path,
        format="gztar",
        root_dir=source
    )

    print(f"Backup created: {backup_path}.tar.gz")


source = r"D:\downloads\Desktop\Anish\Python_for_Dev0ps"
destination = r"D:\downloads\Desktop\Anish\Python_for_Dev0ps\backups"

backup_files(source, destination)
