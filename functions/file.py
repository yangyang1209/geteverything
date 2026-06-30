import os
import shutil
from pathlib import Path

class File:
    def __init__(self):
        pass
    def new(self,file_path,source=None,string=None):
        try:
            filepath=Path(file_path)
            sourcepath=Path(source)
            if filepath.exists():
                print('文件已存在')
            else:
                with open(str(filepath),'w',encoding='utf-8') as f:
                    if str(sourcepath)==None:
                        if string!=None:
                            f.write(string)
                    elif os.path.isabs(str(sourcepath)) and os.path.isfile(str(sourcepath)):
                        if string!=None:
                            print('无法同时写入文件与文本')
                        else:
                            shutil.copy(str(sourcepath),file_path)
                    else:
                        print('路径不正确')
        except:
            print('输入不正确')
    def typeit(self,file_path):
        try:
            filepath=Path(file_path)
            with open(str(filepath),'r') as f:
                text=f.read()
                print(text)
        except FileNotFoundError:
            print('文件已存在')
        except:
            print('输入不正确或不支持文件')
