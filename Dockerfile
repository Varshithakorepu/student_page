FROM eclipse-ternium-17jdk
COPY /app .
RUN -p install requirements.txt
EXPOSE 8081
CMD['python','app.py','index.html']