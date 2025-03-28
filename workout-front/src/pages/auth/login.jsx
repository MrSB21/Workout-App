import React, { useEffect, useState } from 'react';

const Login = () => {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');


    useEffect(() => {
        console.log('here i am');
        
    },[])

    const handleSubmit = (e) => {
        e.preventDefault();
        // handle login logic here
        console.log('Logging in with:', { email, password });
    };

    return (
        <div style={styles.container}>
            <h2>Login</h2>
            <form onSubmit={handleSubmit} style={styles.form}>
                <div style={styles.formGroup}>
                    <label style={styles.label}>Email:</label>
                    <input
                        type="email"
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                        style={styles.input}
                        required
                    />
                </div>
                <div style={styles.formGroup}>
                    <label style={styles.label}>Password:</label>
                    <input
                        type="password"
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                        style={styles.input}
                        required
                    />
                </div>
                <button type="submit" style={styles.button}>Login</button>
            </form>
        </div>
    );
};

const styles = {
    container: {
        maxWidth: 400,
        margin: '50px auto',
        padding: 20,
        border: '1px solid #ccc',
        borderRadius: 5,
        textAlign: 'center'
    },
    form: {
        display: 'flex',
        flexDirection: 'column'
    },
    formGroup: {
        marginBottom: 15,
        textAlign: 'left'
    },
    label: {
        display: 'block',
        marginBottom: 5
    },
    input: {
        width: '100%',
        padding: 8,
        boxSizing: 'border-box'
    },
    button: {
        padding: 10,
        backgroundColor: '#28a745',
        color: '#fff',
        border: 'none',
        borderRadius: 3,
        cursor: 'pointer'
    }
};

export default Login;