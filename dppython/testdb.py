from turbodbc import connect, make_options
import fddiscovery

connection = connect(driver="/usr/local/lib/libtdsodbc.so",
                     server="localhost",
                     port="1433",
                     database="mydb",
                     uid="SA",
                     pwd="your-Strong-123_Password")

cursor = connection.cursor()
cursor.execute('''SELECT * FROM flight''')
d = cursor.fetchallarrow()

res = fddiscovery.search(d.to_batches())
print(res)
print(len(res))
