async function generateBlog(){

    const topic = document.getElementById("topic").value;

    if(topic===""){

        alert("Enter Blog Topic");

        return;

    }

    document.getElementById("loading").innerHTML="Generating Blog...";

    document.getElementById("blog").innerHTML="";

    const response = await fetch("/generate",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            topic:topic
        })

    });

    const data = await response.json();

    document.getElementById("loading").innerHTML="";

    document.getElementById("blog").innerHTML=data.blog;

}