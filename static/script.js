async function generateBlog(){

    let topic = document.getElementById("topic").value;

    let result = document.getElementById("result");
    let loading = document.getElementById("loading");


    if(topic.trim() === ""){
        alert("Please enter a topic");
        return;
    }


    loading.style.display = "block";

    try{

        let response = await fetch("/generate",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                topic:topic
            })

        });


        let data = await response.json();


        // Only update blog section
        result.innerHTML = data.blog;


    }

    catch(error){

        result.innerHTML="Error generating blog";

    }


    loading.style.display="none";

}

function downloadBlog() {
    const blogText = document.getElementById('result').innerText;
    
    // Check if there is actual blog content to download
    if (!blogText.trim() || blogText.includes("Your blog will appear here...")) {
        alert("Please generate a blog post first before downloading!");
        return;
    }

    // Create a downloadable text file
    const blob = new Blob([blogText], { type: 'text/plain' });
    const link = document.createElement('a');
    
    link.href = URL.createObjectURL(blob);
    link.download = 'generated_blog.txt';
    
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

function clearBlog() {
    document.getElementById('topic').value = '';
    document.getElementById('result').innerText = 'Your blog will appear here...';
}