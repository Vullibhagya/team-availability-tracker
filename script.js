async function loadMembers(){

    const response = await fetch("/members");

    const members = await response.json();

    const div = document.getElementById("members");

    div.innerHTML = "";

    members.forEach(member=>{

        div.innerHTML += `
        <div class="member">
            <h3>${member.name}</h3>
            <p>Status:
            <strong>
            ${member.available ? "Available" : "Unavailable"}
            </strong>
            </p>

            <button onclick="toggleStatus(${member.id}, ${!member.available})">
            ${member.available ? "Mark Unavailable" : "Mark Available"}
            </button>

        </div>
        `;
    });

}

async function toggleStatus(id,status){

    await fetch("/toggle",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            id:id,
            available:status
        })

    });

    loadMembers();

}

loadMembers();