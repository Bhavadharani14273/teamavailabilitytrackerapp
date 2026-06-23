async function loadUsers() {

    const response = await fetch('/users');
    const users = await response.json();

    let html = '';

    users.forEach(user => {

        html += `
        <div class="card">
            <h3>${user.name}</h3>

            <p class="${user.available ? 'available' : 'unavailable'}">
                ${user.available ? 'Available' : 'Unavailable'}
            </p>

            <button onclick="toggleUser(${user.id})">
                Change Status
            </button>
        </div>
        `;
    });

    document.getElementById('users').innerHTML = html;
}

async function toggleUser(id){

    await fetch(`/toggle/${id}`,{
        method:'POST'
    });

    loadUsers();
}

loadUsers();