Ömer Bilal Bülbül 
260444029

python dilinde sunucu ve istemci.

İstemci sunucuya bağlanıyor ve iki tane sayı gönderiyor sunucu bu sayıları toplayıp sonucu tekrar istemciye yolluyor.


Önce Powershell üzerinden sunucuyu açıyoruz:python server.py

sonra başka bir terminal açıp istemciyi çalıştırıyoruz:python client.py



bind: Sunucunun kullanacağı IP adresini ve portu belirler.

listen: Sunucuyu gelen bağlantıları beklemeye hazır hale getirir.

accept: Gelen istemci bağlantısını kabul eder.

Sunucu çalışmıyorsa istemci bağlantı kuramaz ve bağlantı hatası oluşur.

Sunucu çalışmıyorsa istemci bağlantı kuramaz ve bağlantı hatası (ConnectionRefusedError) oluşur.

3. Sunucu bir istemciyle konuşurken ikinci bir istemci bağlanmaya çalışırsa ne olur?

Sunucu tek thread ile çalıştığı için ilk istemciyle iletişimini bitirmeden ikinci istemciye cevap veremez. İkinci istemci bekleyebilir veya bağlantı zaman aşımına uğrayabilir.