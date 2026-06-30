import requests
from pathlib import Path
import os

class Web:
    def __init__(self):
        pass
    def html(self,address,path):
        try:
            savepath=Path(path)
            file=requests.get(address)
            if savepath.exists():
                    raise FileExistsError
            with open(savepath,'w',encoding='utf-8') as f:
                if os.path.isabs(str(savepath)) and os.path.isfile(str(savepath)):
                    f.write(file.text)
        except requests.exceptions.Timeout:
            print('请求超时')
        except requests.exceptions.ConnectionError:
            print('连接失败')
        except requests.exceptions.MissingSchema or requests.exceptions.InvalidURL:
            print('网址错误或不支持')
        except FileExistsError:
            print('文件已存在')
        except:
            print('无法保存文件')
