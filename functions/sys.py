import psutil
import subprocess
from time import sleep

class Sys:
    def __init__(self):
        pass
    def cpu(self,type,print_mode=True):
        if print_mode==True:
            if type=='使用率':
                return f'CPU使用率为{psutil.cpu_percent(interval=1)}%'
            if type=='频率':
                return f'CPU频率为{psutil.cpu_freq()}'
        if print_mode==False:
            if type=='使用率':
                return psutil.cpu_percent(interval=1)
            if type=='频率':
                return psutil.cpu_freq()
    def memory(self,type,print_mode=True):
        if print_mode==True:
            if type=='使用率':
                return f'内存使用率为{psutil.virtual_memory().percent}'
    def sysinfo(self):
        sleep(0.5)
        print('程序运行中')
        result=subprocess.run(['systeminfo'],capture_output=True,text=True)
        return result.stdout
