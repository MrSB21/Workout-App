# Git Branch Naming Policy

To maintain consistency and clarity across our GitLab repository, all branches must follow a specific naming convention. This policy ensures that branches are easily identifiable and organized.

---

## Branch Naming Convention

All branch names must follow this format:


```
[service-name]-[feature-or-fix]-[feature/bug-title]-[contributor-name]
```


### Components:
1. **Service Name**: The name of the service or module the branch relates to.
   - Allowed values: `frontend`, `auth-service`, `user-service`, `workout-service`, `health-progress-service`.
2. **Type**: Indicates whether the branch is for a new feature or a bug fix.
   - Allowed values: `feature`, `fix`.
3. **Feature/Bug Title**: A short, descriptive title for the feature or bug fix.
   - Use alphanumeric characters, hyphens (`-`), or underscores (`_`).
   - Avoid spaces or special characters.
4. **Contributor Name**: The name of the person creating the branch.
   - Allowed values: `amir`, `ritwik`, `shivasmi`, `deepro`, `suraj`, `arpit`, `ishwari`.

---

## Examples of Valid Branch Names

Here are some examples of correctly named branches:

- `frontend-feature-add-login-button-amir`
- `auth-service-fix-reset-password-ritwik`
- `user-service-feature-update-profile-shivasmi`
- `workout-service-fix-calorie-calculation-deepro`
- `health-progress-service-feature-add-charts-suraj`

---

## How to Create a Branch

### Manually
1. Ensure you are on the `dev` branch and have the latest changes:
   ```bash
   git checkout ded
   git pull origin dev

2. ```bash
    git checkout -b [service-name]-[feature-or-fix]-[feature/bug-title]-[contributor-name]
```

Example:

```bash
    git checkout -b frontend-feature-add-login-button-amir
```